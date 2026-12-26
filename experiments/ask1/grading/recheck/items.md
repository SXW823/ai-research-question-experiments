子题 闭环长期预测：把模型的输出再送回输入，让它自己持续预测下去，例如预测混沌系统。
=== N541 ===
最终目的：帮用轻量模型做长期推演的工程师（如电网波动或气象预测），解决模型单步很准、但连续自主预测很快跑偏的难题。若成立，调试时就应主动裁掉部分单步最强的内部单元；若不成立，则继续只删低效单元并靠常规参数约束。
问题：在混沌系统的闭环长期预测中，训练读出层前主动剔除一小部分开环单步贡献度最高（而非最低）的储备池节点，能否延长闭环有效预测时长并减小长期吸引子统计偏差？
为什么值得问：传统方法只删低贡献节点。但在闭环反馈下，单步拟合最活跃的节点往往对微小扰动高度敏感，易放大累积误差致轨迹发散；主动剔除它们，可能以微小单步代价换取长期稳定。
怎样检验：在洛伦兹系统上，同比例梯度对比无删减、删低贡献节点与删高贡献节点三种方案，测量闭环有效预测时长和长期状态分布偏差。若删高贡献节点在各比例下均不优于前两者，则设想错误。
最接近的论文（另一人查到）：
- Reducing network size and improving prediction stability of reservoir computing https://ar5iv.labs.arxiv.org/html/2003.03178
- Rethinking Reservoir Pruning: A Dynamical Perspective for Echo State Networks https://arxiv.org/pdf/2608.04593

子题 谱半径与工作点：连接矩阵的谱半径等参数决定储备池的动力学处在稳定、临界还是混沌状态，进而影响任务表现。
=== N508 ===
最终目的：帮做时序预测或低功耗硬件的工程师，解决把谱半径调到临界点仍效果不佳的难题。若成立，需将输入正负号规则与跳跃间隔联合设计；若不成立，继续只按谱半径独立调参即可。
问题：在带等间隔双向跳跃的环形储备池中，当输入权重正负号周期与跳跃间隔整除对齐时，是否会使实际工作点显著偏离谱半径指示的临界状态，导致最优谱半径与记忆、预测表现明显漂移？
为什么值得问：学界普遍假定谱半径独立决定储备池离临界或混沌边界的距离。但在对称环形跳跃结构中，输入正负号若与跳跃间隔对齐，可能只激发快衰减状态而绕开决定谱半径的慢衰减状态，使谱半径标定有效工作点时失效。
怎样检验：固定节点数、跳跃权重比及多档谱半径，比较输入符号周期与跳跃间隔对齐和错开两种排布，测量回声状态临界边界、短时记忆容量与预测误差。若两类排布下实测临界边界、最优谱半径及任务表现基本一致，则设想为错。
最接近的论文（另一人查到）：
- Input-to-State Representation in Linear Reservoirs Dynamics https://arxiv.org/pdf/2003.10585
- Simple Deterministically Constructed Cycle Reservoirs with Regular Jumps https://petertino.github.io/web/PAPERS/esn_jumps.pdf

子题 读出层训练：储备池状态怎样变成输出，包括读出层的形式、训练数据量和训练方法。
=== N579 ===
最终目的：帮缺乏历史数据的时间序列预测使用者降低数据需求并简化读出层。若答案肯定，小样本时只需读取少数关键节点即可训练读出层；若否定，则仍需全节点读出并精细调节正则化。
问题：在带等间隔双向跳跃连接的环形储备池中，当训练数据量少于节点数时，按跳跃位置选取部分节点训练线性读出层，能否比全节点岭回归和随机选节点获得更低预测误差？
为什么值得问：确定性环形节点相邻状态高度相关，小样本全节点读出易过拟合；跳跃节点汇聚多尺度记忆，但是否适合作为精简读出层尚未明确。
怎样检验：在同节点数且各自调至最优参数的带跳跃环形与随机储备池上，变化训练数据量，比较按跳跃选节点、随机选节点和全节点岭回归的预测误差及正则化敏感度。若小样本下跳跃选节点不优于随机选节点或差于全节点，则设想错误。
最接近的论文（另一人查到）：
- Simple Deterministically Constructed Cycle Reservoirs with Regular Jumps https://petertino.github.io/web/PAPERS/esn_jumps.pdf
- Effective Training Principles of Physical Reservoirs https://arxiv.org/html/2606.10130v1
- Pruning and Regularisation in Reservoir Computing: a First Insight https://www.esann.org/sites/default/files/proceedings/legacy/es2008-88.pdf

子题 噪声：输入噪声、节点内部噪声和测量噪声怎样影响储备池的状态与读出。
=== N817 ===
最终目的：帮研发光学或电路储备池硬件的工程师降低成本。若预测失效主因是节点间同步噪声而非单节点随机噪声，就不必高价提升每个元件精度，而应优先隔离共享电源或光源；反之则应集中降低单节点噪声。
问题：总噪声强度相同时，节点内部噪声与测量噪声的跨节点同步相关性，是否会经由储备池循环连接与读出加权，比单节点独立噪声更易导致读出失效？
为什么值得问：现有研究多假设节点噪声相互独立，仅用总信噪比衡量抗噪性，忽略了硬件共享电源或温漂带来的同步干扰。独立噪声可在读出加权中抵消，同步噪声如何经循环态影响读出却缺乏清晰认识。
怎样检验：在时序预测任务中固定总噪声方差，对比不同跨节点相关系数及谱半径下的内部噪声与测量噪声，测量状态相关度与读出预测误差。若误差仅取决于总方差，或同步噪声能被读出权重轻易抵消而不恶化，则设想错误。
最接近的论文（另一人查到）：
- Impact of white Gaussian internal noise on analog echo-state neural networks https://arxiv.org/html/2405.07670v1
- A Note on Noisy Reservoir Computation https://arxiv.org/pdf/2302.10862

子题 谱半径与工作点：连接矩阵的谱半径等参数决定储备池的动力学处在稳定、临界还是混沌状态，进而影响任务表现。
=== N444 ===
最终目的：帮助做物理储备池的工程师解决调不好工作状态的难题。若设想成立，他们就不能照搬老办法把系统调到临界附近，而应按测量位置数和噪声大小，把系统调得更稳定；若不成立，沿用原调参法即可。
问题：固定线性读出维度，从单时刻多位置测量改为少位置多时刻测量时，储备池的最佳谱半径是否向更小的稳定区偏移，且随测量噪声增大而加剧？
为什么值得问：研究者常认为最佳谱半径由任务和内部动力学决定，多在临界点附近。但少位置多时刻采样已自带短期记忆，临界点附近的慢衰减反而使相邻时刻响应高度冗余并放大噪声，令临界工作点不再最优。
怎样检验：在非线性时间序列预测任务上，固定读出维度，比较单时刻多位置与少位置多时刻测量，扫描谱半径与测量噪声，测预测误差和最佳谱半径偏移量。若两者最佳谱半径重合，或随噪声增大不向稳定区偏移，则设想错误。
最接近的论文（另一人查到）：
- Model-Size Reduction for Reservoir Computing by Concatenating Internal States Through Time https://pdf.arxiv.org/pdf/2006.06218
- Time Shifts to Reduce the Size of Reservoir Computers https://arxiv.org/pdf/2205.02267
- Post-processing methods for delay embedding and feature scaling of reservoir computers https://pmc.ncbi.nlm.nih.gov/articles/PMC11772693/

子题 输入编码与缩放：外部信号进入储备池前怎样编码、放大或缩小，以及送到哪些节点。
=== N780 ===
最终目的：帮用小型低功耗芯片做设备监测的工程师，解决传感器太多、小储备池装不下又漏报罕见故障的难题。若有效，工程上会从全接入改为删冗余输入并分流罕见信号；若无效，则放弃精简输入，转而扩容。
问题：在节点受限的多通道任务中，断开冗余输入，并将低频但不可替代的通道单独送入慢响应节点子群（允许略高延迟），相比全通道固定编码，能否同时降低常态误差并提高罕见事件检出率？
为什么值得问：学界默认全部输入固定缩放持续接入能保留信息。但在节点有限的高维非平稳流中，冗余通道挤占动态容量、干扰解码；若简单按活跃度裁剪又会丢失罕见关键信号，使该前提失效。
怎样检验：在多传感器故障预测与高维混沌任务上，固定节点数，对比全通道固定编码、按方差裁剪编码与本方案。测常态误差、罕见事件召回率及延迟。若常态误差不降或召回率低于全通道基线，则设想错误。
最接近的论文（另一人查到）：
- Restricted Reservoirs on Heterogeneous Timescales https://eprints.whiterose.ac.uk/219022/1/_ICANN_2024_Restricted_Reservoirs_on_Heterogeneous_Timescales.pdf
- Detecting Faults at the Edge via Sensor Data Fusion Echo State Networks https://pmc.ncbi.nlm.nih.gov/articles/PMC9030568/
- Exploiting Multiple Timescales in Hierarchical Echo State Networks https://ar5iv.labs.arxiv.org/html/2101.04223

子题 储备池拓扑：储备池内部节点怎样连接。常见选择有随机稀疏连接、环形连接、小世界网络，以及取自真实脑连接的网络。
=== N188 ===
最终目的：帮助用储备池做长期实时预测（如电网负荷或设备故障预警）的工程师，解决模型运行久了因数据规律变化而越测越不准、整体翻新又会短暂失灵的难题。若成立，就该分块轮流小改网络结构；若不成立，仍沿用固定结构或停机整体重训。
问题：面向规律持续变化的时序预测，把储备池分成若干子区，按错峰周期逐区删去弱连接、保留强连接并补建少量新连接，能否比固定拓扑和全网同步更新更稳、更准？
为什么值得问：现有拓扑研究多关注静态结构或全网同步调整，前者长期易僵化，后者易引发预测骤降；错峰局部微调兼顾历史主干与局部更新，鲜有研究验证其是否真能防止性能崩塌。
怎样检验：在多组规律漂移的时序预测任务上，对比分区错峰微调、固定拓扑和全网同步微调，测长期均方根误差、更新瞬间的误差尖峰及记忆容量。若错峰方案长期误差不更低，或尖峰未显著减小，则设想错误。
最接近的论文（另一人查到）：
- An Online Structural Plasticity Rule for Generating Better Reservoirs https://arxiv.org/pdf/1604.05459
- Self-Organizing Recurrent Stochastic Configuration Networks for Nonstationary Data Modelling https://arxiv.org/html/2410.10072v1
- Loss of plasticity in deep continual learning https://pmc.ncbi.nlm.nih.gov/articles/PMC11338828/

子题 闭环长期预测：把模型的输出再送回输入，让它自己持续预测下去，例如预测混沌系统。
=== N646 ===
最终目的：帮助用储备池做气象、电网或设备长期趋势推演的工程师，解决模型自反馈久了突然发散或失真的难题。若有效，可在训练后定向删减节点来稳住长期预测；若无效，则应放弃此类删减，专注调优正则化或网络参数。
问题：储备池开环训练后，刻意移除读出权重幅值最大的一小部分节点并重算读出层，能否比调优岭回归更有效地延长闭环预测时长并维持长期统计特性？
为什么值得问：常见做法只移除低贡献节点来减负，却少见反向删去高贡献节点。开环拟合权重最大的节点常对单步误差最敏感，转入闭环后易放大反馈偏差导致失稳；移除它们或能迫使读出层依赖更稳健的冗余状态。
怎样检验：在洛伦兹等混沌系统上，对比移除大权重节点重训与最优岭回归、移除小权重节点及随机移除；测闭环有效预测时长、长期分布误差与发散率。若各移除比例下该法均未优于最优岭回归或随机移除，即证设想错误。
最接近的论文（另一人查到）：
- Reducing network size and improving prediction stability of reservoir computing https://ar5iv.labs.arxiv.org/html/2003.03178
- Rethinking Reservoir Pruning: A Dynamical Perspective for Echo State Networks https://arxiv.org/pdf/2608.04593

子题 谱半径与工作点：连接矩阵的谱半径等参数决定储备池的动力学处在稳定、临界还是混沌状态，进而影响任务表现。
=== N481 ===
最终目的：帮助研发光计算或类脑硬件的工程师。这类芯片造好后内部参数难微调，工作状态易偏离最佳点。若答案肯定，工程师可外接可换模块来复用旧芯片；若否定，就必须在制造前预留昂贵的内部调权电路。
问题：保持核心储备池内部权重不变，仅将其与不同谱半径的辅助子网耦合，能否把整体工作点连续调至临界区，并获得与全局缩放相当的精度及更强抗噪性？
为什么值得问：传统方法靠全局乘系数来缩放谱半径，但物理储备池难以等比例调权。现有模块化储备池多同步优化全网，尚不清楚固定核心、仅换辅助子网能否主导整体工作点并保持抗噪能力。
怎样检验：在混沌序列预测与带噪分类任务中，对比固定核心加可换子网与常规全局缩放两组储备池，测量最大李雅普诺夫指数、记忆容量及不同噪声下的误差。若换子网无法将整体调入临界区，或临界区误差更差且无抗噪优势，则设想错误。
最接近的论文（另一人查到）：
- Controlling extended criticality via modular connectivity https://arxiv.org/pdf/2104.07939
- Exploiting Multiple Timescales in Hierarchical Echo State Networks https://arxiv.org/pdf/2101.04223

子题 多时间尺度：信号同时含有快变化和慢变化时，储备池怎样兼顾两者。
=== N233 ===
最终目的：帮实时信号预测系统的设计者在不增加算力的前提下，同时抓住信号的突发波动与长期趋势。若单向连接更优，就改用定向连接；否则沿用随机连接，或将快慢变化拆开分别处理。
问题：在混合快、慢泄漏率节点的储备池中，采用快向慢或慢向快的单向连接，能否比随机双向连接更准地同时预测快慢信号？
为什么值得问：现有混合泄漏率储备池多用随机双向连接，快节点的剧烈波动会干扰慢节点的长时记忆，慢节点的缓慢漂移也可能滞后快节点响应；单向连接能否在不增规模时减轻这种互扰，尚缺系统检验。
怎样检验：在含快慢成分的信号预测任务上，固定节点数、泄漏率分布和谱半径，比较随机双向、快向慢单向、慢向快单向和完全解耦四种连接，测量快分量、慢分量及整体预测误差。若两种单向连接的整体误差均不低于随机双向或完全解耦，则设想不成立。
最接近的论文（另一人查到）：
- Exploiting Multiple Timescales in Hierarchical Echo State Networks https://arxiv.org/pdf/2101.04223
- Reservoir Computing with Diverse Timescales for Prediction of Multiscale Dynamics https://arxiv.org/pdf/2108.09446
- Modelling and evaluating restricted ESNs on single- and multi-timescale problems https://link.springer.com/article/10.1007/s11047-024-10004-7

子题 噪声：输入噪声、节点内部噪声和测量噪声怎样影响储备池的状态与读出。
=== N103 ===
最终目的：帮在易受干扰硬件上搭建储备池的开发者，解决抗噪时不知该改连接还是调算法的难题。若设想成立，遇内部噪声须加跳跃连接或改读出训练；若不成立，只调现有读出参数即可。
问题：在相同节点数下，相比测量与输入噪声，节点内部噪声是否因沿单向环逐级累积产生强跨节点误差相关，使常规读出正则化在简单环上明显失效，而加入等间隔双向跳跃连接后显著缓解？
为什么值得问：研究者常将节点内部噪声与测量噪声同视为独立状态扰动，认为常规读出正则化可统一抑制，且简单环调优后能媲美复杂结构。但单向环中内部噪声会沿环回流累积，破坏节点误差独立前提，可能打破这一共识。
怎样检验：等节点数下，将简单环、等间隔双向跳跃环与随机储备池调至无噪最优，分别注入等方差的输入、内部和测量噪声，测读出误差与节点误差相关性。若三者在内部与测量噪声下的误差排序一致且正则化抑噪效果相近，则设想为错。
最接近的论文（另一人查到）：
- Reservoir Computing Approach to Robust Computation using Unreliable Nanoscale Networks https://arxiv.org/pdf/1405.0296
- Impact of white Gaussian internal noise on analog echo-state neural networks https://arxiv.org/html/2405.07670v1
- Simple Deterministically Constructed Cycle Reservoirs with Regular Jumps https://petertino.github.io/web/PAPERS/esn_jumps.pdf

子题 闭环长期预测：把模型的输出再送回输入，让它自己持续预测下去，例如预测混沌系统。
=== N389 ===
最终目的：帮做长期气象或负荷推演的工程师，解决模型单步准、连续推演却迅速跑偏崩溃的难题。若成立，调试就不该只留单步最准的节点，而要主动裁掉易放大误差的强节点；若不成立，继续常规只删弱节点即可。
问题：在混沌系统闭环预测中，主动剪除一小部分对开环单步拟合贡献最高的储备池节点并重训读出层，能否比不剪枝或剪除弱节点更延长有效预测时间并降低长期统计偏差？
为什么值得问：研究者普遍认为开环拟合贡献大的节点是核心，剪枝只应删弱节点。但在强混沌闭环中，输出误差不断反馈，部分高贡献节点对输入扰动最敏感，闭环时会率先放大误差、破坏吸引子稳定，使该前提失效。
怎样检验：在洛伦兹等混沌系统上，固定储备池并调优正则化，对比不剪枝、剪弱节点与剪高贡献节点重训，测闭环有效预测时间与长期分布误差。若各剪枝比例下剪高贡献节点均未显著优于前两者，则设想错误。
最接近的论文（另一人查到）：
- Reducing network size and improving prediction stability of reservoir computing https://ar5iv.labs.arxiv.org/html/2003.03178
- Rethinking Reservoir Pruning: A Dynamical Perspective for Echo State Networks https://arxiv.org/pdf/2608.04593

子题 读出层训练：储备池状态怎样变成输出，包括读出层的形式、训练数据量和训练方法。
=== N816 ===
最终目的：帮助做工业故障监测等应用的工程师，解决标注数据极少时储备池计算易学偏、预测不准的难题。若答案肯定，可先用无标注正常数据筛掉冗余读出特征，再用极少标注训练；若否定，则只需沿用常规线性读出训练。
问题：在极少标注训练前，从海量随机非线性读出特征中，仅凭无标注正常输入同时剔除响应过弱与过强的特征，仅留极少中间特征做线性拟合，能否比常规岭回归显著降低测试误差？
为什么值得问：现有读出训练依赖标注数据做正则化或稀疏筛选，样本极少时易失效；无标注筛选常只去弱留强，忽视正常态下响应过强的特征易被背景波动主导，掩盖罕见异常信号。
怎样检验：在时序异常检测与小样本分类基准上，比较双阈值预筛与岭回归、稀疏回归及单阈值去弱预筛，测量各标注量下的测试误差与留存率；若小样本区误差未显著低于各基线，或剔除强响应特征反而增大误差，即证设想错误。
最接近的论文（另一人查到）：
- On the choice of the non-trainable internal weights in random feature maps for forecasting chaotic dynamical systems https://arxiv.org/pdf/2408.03626
- Effective Training Principles of Physical Reservoirs https://arxiv.org/html/2606.10130v1
- SpaRCe: Improved Learning of Reservoir Computing Systems through Sparse Representations https://arxiv.org/pdf/1912.08124

子题 物理储备池：用光学、电子、机械或流体等真实物理系统充当储备池。
=== N212 ===
最终目的：帮助研制低成本物理储备池硬件的工程师解决处理太慢的难题。若成立，就改用随元件反应快慢调节节奏的方案来提速；若不成立，就继续用简单的等间隔电路，避免白增硬件成本。
问题：当物理节点的响应时间随输入幅度显著变化时，按各状态实际响应快慢不等间隔划分虚拟节点，能否在保持同等预测精度下缩短延迟周期？
为什么值得问：研究者普遍把延迟时间等分，默认节点响应时间恒定。但真实非线性物理节点在不同幅度下响应快慢不同，等间隔划分会使慢区相邻节点高度重复、快区失去相互影响，徒增延迟等待。
怎样检验：在响应速度随幅度变化的电子或光学延迟储备池上，保持虚拟节点数和掩码幅度不变，对比等间隔与按实际响应快慢调整的不等间隔划分，测量时间序列预测误差及同等精度下的最短延迟周期。若误差未降且周期未缩短，则设想不成立。
最接近的论文（另一人查到）：
- Time-multiplexed Reservoir Computing with Quantum-Dot Lasers: Does more complexity lead to better performance? https://arxiv.org/html/2411.02032v1
- Tackling the Trade-Off Between Information Processing Capacity and Rate in Delay-Based Reservoir Computers https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2019.00210/pdf
- Boosting reservoir computer performance with multiple delays https://physics.aps.org/featured-article-pdf/10.1103/PhysRevE.109.054203

子题 记忆容量：储备池能把过去的输入保留多久、保留多少，以及这与任务需要的关系。
=== N972 ===
最终目的：帮边缘设备时序系统工程师解决硬件受限且不知任务需“记多久”的难题。若成立，出厂前即可筛出通用高记忆储备池，免去换任务重调参；若不成立，则须按任务单独调参，不必耗算力预筛选。
问题：固定规模且未知任务时，先建超大规模随机储备池，仅用无任务白噪声双向剔除响应过弱与易饱和发散节点后保留目标规模，能否比同规模全局调参储备池同时提升总记忆容量与跨延迟均衡度？
为什么值得问：现有方法多靠全局调参或按单一任务剪枝，难兼顾长短延迟需求。此问检验记忆瓶颈源于全局参数还是极端节点拖累，明确无任务双向预筛选能否释放小池记忆潜力。
怎样检验：对比同规模双向预筛选、单向筛选与最优全局调参储备池，测线性与非线性总记忆容量、各延迟衰减曲线及长短延迟任务误差。若总容量未显著提升，或只增短期记忆却缩短最长保留步长、损及非线性任务，则设想错误。
最接近的论文（另一人查到）：
- Node pruning reveals compact and optimal substructures within large networks https://arxiv.org/html/2505.02522
- Rethinking Reservoir Pruning: A Dynamical Perspective for Echo State Networks https://arxiv.org/pdf/2608.04593

子题 延迟型储备池：用一个带延迟反馈的非线性节点，在时间上展开成许多虚拟节点。
=== N221 ===
最终目的：帮用延迟型储备池处理多路高速实时信号的开发者，解决单路输入稍有延迟就令整体判断全错的难题。若方案有效，硬件只需加一条提前传偏移的轻量线路；若无效，就仍须用高成本缓存对齐信号。
问题：在多路复用的延迟型储备池中，某路输入发生随机时间抖动时，用提前到达的偏移估计动态微调该周期输入掩码的相位，能否在不增缓存延迟的前提下阻止单路失步向其余虚拟节点扩散？
为什么值得问：现有延迟型储备池多假设输入严格同步并采用静态掩码，单路失步会经反馈环污染全部虚拟节点。若提前调相即可在入口处对冲失步，就能省去耗能缓存，突破其在异步实时场景的瓶颈。
怎样检验：在多路非线性信号预测中给单路注入随机时间抖动，对比静态掩码与动态调相掩码，测各路预测误差、跨路误差扩散度与处理时延。若动态调相的误差或扩散度不显著低于静态掩码，即证设想错误。
最接近的论文（另一人查到）：
- Analog input layer for optical reservoir computers https://arxiv.org/pdf/1406.3238
- Multi-task Photonic Reservoir Computing https://arxiv.org/pdf/2407.21189

子题 储备池拓扑：储备池内部节点怎样连接。常见选择有随机稀疏连接、环形连接、小世界网络，以及取自真实脑连接的网络。
=== N246 ===
最终目的：帮在设备监测等少数据场景部署预测模型的工程师，解决随机储备池表现时好时坏的难题。若成立，应改用固定规整连接，不再扩大随机网络或多次取平均；若不成立，则沿用随机平均即可。
问题：在少样本且读出层强正则化时，随机稀疏储备池的种子波动是否主要由偶然短闭环主导，使环形等无短闭环拓扑比扩大随机规模或平均多实例更稳、误差更低？
为什么值得问：学界默认随机拓扑的种子波动可靠大网络或多实例平均消除。但少样本强正则化下，读出层仅依赖少数高幅值节点状态；偶然短闭环若主导这些状态且偏离任务记忆，扩大规模或平均都难消干扰。
怎样检验：在少样本强正则化预测任务中，对比同节点数的随机稀疏、多实例平均与环形等无短闭环拓扑，测多种子误差均值、方差及短闭环数与误差相关性。若前两者误差和方差不高于后者，或波动与短闭环无关，则设想错误。
最接近的论文（另一人查到）：
- Minimal Deterministic Echo State Networks Outperform Random Reservoirs in Learning Chaotic Dynamics https://arxiv.org/html/2507.06050v1
- On the Statistical Challenges of Echo State Networks and Some Potential Remedies https://ar5iv.labs.arxiv.org/html/1802.07369
- Reservoir Computing Approach to Robust Computation using Unreliable Nanoscale Networks https://arxiv.org/pdf/1405.0296

子题 多时间尺度：信号同时含有快变化和慢变化时，储备池怎样兼顾两者。
=== N938 ===
最终目的：帮在低算力设备上分析复杂传感数据的工程师，解决模型顾了瞬时波动就忘掉长期趋势的难题。若方案有效，可用单个小储备池加轻量输入缓存替代笨重的多层网络；若无效，则应坚持多尺度并行设计。
问题：在单一储备池输入端增设缓存，当内部状态接近饱和时放慢输入注入、仅在缓存将满时强制加速，这种动态节流机制能否防止快变突发冲毁慢变记忆，同时维持快变预测精度？
为什么值得问：现有方法多靠多泄漏率或并联子池被动适配，仍要求输入即时全量注入，高频突发易致节点饱和并抹除慢变记忆。允许输入适度滞留的主动节流，跳出了静态调参框架。
怎样检验：在快慢叠加的合成与真实时序任务中，对比动态节流、传统即时注入和多泄漏率储备池，测量快慢分量预测误差、长时记忆容量与节点饱和度。若延迟导致快变误差激增，或综合误差不及多泄漏率方案，则设想失败。
最接近的论文（另一人查到）：
- Optimization and Applications of Echo State Networks with Leaky Integrator Neurons https://www.ai.rug.nl/minds/uploads/leakyESN.pdf
- Reservoir self-control (Jaeger technical report) https://www.ai.rug.nl/minds/uploads/ReservoirSelfControl_Techrep.pdf
- Reservoir Computing with Diverse Timescales for Prediction of Multiscale Dynamics https://arxiv.org/pdf/2108.09446

子题 物理储备池：用光学、电子、机械或流体等真实物理系统充当储备池。
=== N280 ===
最终目的：帮硬件厂商解决物理储备池器件精度难控、造价高的问题。若肯定，可弃用昂贵精密工艺，改用廉价粗糙阵列加出厂快筛；若否定，仍须投入成本提高器件一致性。
问题：在任务未知且读出通道受限时，对高离散物理储备池仅凭背景激励筛除无响应与过度响应的大多数单元、只留极少数，能否在未见任务上优于同规模高精度一致阵列？
为什么值得问：学界普遍默认物理储备池须抑制工艺偏差并利用全部器件。但读出噪声与样本有限时，迟钝节点浪费通道，易放大背景扰动的节点恶化漂移；先大基数造差异再双向筛除两端，可能反超精密均质阵列。
怎样检验：在含器件偏差的电子或光学储备池中，固定读出通道数，对比三组：高离散阵列经背景激励双向筛除留下的少量节点、同阵列随机抽取节点、高精度一致阵列。测多类未见时序任务预测误差；若筛除组未优于随机组，或误差高于一致阵列，则设想错误。
最接近的论文（另一人查到）：
- Effective Training Principles of Physical Reservoirs https://arxiv.org/html/2606.10130v1
- Simulation platform for pattern recognition based on reservoir computing with memristor networks https://pmc.ncbi.nlm.nih.gov/articles/PMC9197854/
- Reservoir Computing Approach to Robust Computation using Unreliable Nanoscale Networks https://arxiv.org/pdf/1405.0296

子题 延迟型储备池：用一个带延迟反馈的非线性节点，在时间上展开成许多虚拟节点。
=== N518 ===
最终目的：帮助设计低成本硬件储备池做信号预测的工程师选型。多加延迟回路会提高硬件成本。若能提效，就值得加装等间隔延迟；若无效或变差，就应保留单延迟并改进掩码，省下硬件开销。
问题：在同虚拟节点数并各自调优时，给采用固定规则等幅正负号掩码的延迟型储备池加等间隔、同权重的额外延迟，能否在强非线性时序预测中稳定优于单延迟结构？
为什么值得问：学界常默认给环状储备池加等间隔跳跃连接，在同节点数下能提效。但延迟型储备池共用同一非线性节点且反馈单向，配固定规则掩码时，等间隔延迟易引发周期叠加与状态冗余，该前提可能失效。
怎样检验：固定虚拟节点数，比较单延迟与加等间隔同权重延迟储备池（均用固定规则掩码并调优，设随机掩码组对照），在多类强非线性时序预测中测预测误差与状态有效秩。若固定规则掩码下，加延迟使有效秩明显上升且预测误差均显著下降，则设想错误。
最接近的论文（另一人查到）：
- Boosting reservoir computer performance with multiple delays https://physics.aps.org/featured-article-pdf/10.1103/PhysRevE.109.054203
- Constructing optimized binary masks for reservoir computing with delay systems https://pmc.ncbi.nlm.nih.gov/articles/PMC3887384

子题 输入编码与缩放：外部信号进入储备池前怎样编码、放大或缩小，以及送到哪些节点。
=== N733 ===
最终目的：帮实时融合多路传感器的控制工程师，解决某路信号延迟就引发系统大面积误判的难题。若成立，应把设计重点转向输入端分组送入与动态缩放，而非堆大储备池记忆；若不成立，则继续用随机输入并专注调内部连接。
问题：在多路输入有随机延迟的实时任务中，按通道分组送入节点并用前置到达信号动态缩放，能否比静态随机输入配长记忆储备池更抗延迟抖动？
为什么值得问：学界普遍默认多路输入应静态缩放并随机送入，靠池内长记忆自动对齐。但在异步实时场景下，靠长记忆等待晚到通道会让先到信号滞留并干扰全局状态，输入端先期衔接可能比长期存留更有效。
怎样检验：在带通道随机延迟的多变量实时预测基准上，对比“静态随机输入配长记忆”与“分组送入、前置信号动态缩放配短记忆”，测预测误差、单路延迟下的误差增幅及节点利用率。若后者在延迟波动时误差更高，或记忆越短越差，即设想错误。
最接近的论文（另一人查到）：
- DropIn: Making Reservoir Computing Neural Networks Robust to Missing Inputs by Dropout https://ar5iv.labs.arxiv.org/html/1705.02643
- Robust sensor fusion against on-vehicle sensor staleness https://arxiv.org/html/2506.05780v1
- Reservoir Computing with Delayed Input for Fast and Easy Optimisation https://pmc.ncbi.nlm.nih.gov/articles/PMC8700644/

子题 物理储备池：用光学、电子、机械或流体等真实物理系统充当储备池。
=== N137 ===
最终目的：帮研发高速预测硬件的工程师，解决延迟型物理储备池每步都要等一整圈延迟、处理太慢的难题。若缩短输入保持时间可行，不改硬件就能成倍提速；若不行，就得缩短延迟线或改用多节点方案。
问题：在延迟型物理储备池中，把输入保持时间缩为延迟时间的分数倍，让多步输入在回路内共存并只读缩短周期内的虚拟节点，能否提速的同时维持相当的时序预测精度与记忆容量？
为什么值得问：常规做法让输入占满延迟周期，速度受限。缩短保持时间虽减少虚拟节点数，但新旧输入在回路中叠加，可能补足记忆。弄清提速与精度的权衡，可明确该架构的速度极限。
怎样检验：在实验或仿真中固定延迟时间，比较输入保持时间为延迟时间1倍、1/2、1/4时的预测误差与记忆容量，并对比同速短延迟线方案。若调优掩码与读出权重后误差仍显著上升，或不如短延迟线方案，则设想错误。
最接近的论文（另一人查到）：
- Performance boost of time-delay reservoir computing by non-resonant clock cycle https://arxiv.org/pdf/1905.02534
- The role of delay-times in delay-based Photonic Reservoir Computing https://ar5iv.arxiv.org/html/2112.11830
- Tackling the Trade-Off Between Information Processing Capacity and Rate in Delay-Based Reservoir Computers https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2019.00210/pdf

子题 多时间尺度：信号同时含有快变化和慢变化时，储备池怎样兼顾两者。
=== N792 ===
最终目的：帮做设备故障预警的工程师，解决突发高频干扰冲毁长期趋势判断的难题。若证实根源在节点同步过载，设计就该从单纯拉长记忆转向隔离节点间干扰；反之则沿用现有做法。
问题：面对含突发强高频脉冲的多时间尺度信号，通过分组降低异质泄漏率储备池中慢节点受快扰动的相关性，能否在不增加网络规模下缓解慢节点同步饱和并显著降低慢尺度预测误差？
为什么值得问：研究者普遍认为宽泄漏率分布加随机连接即可兼顾快慢变化。但在突发快脉冲下，共享连接会令大批慢节点同时饱和、集体遗忘；此时瓶颈不在单节点记忆时长，而在慢节点同步失效。
怎样检验：用含突发高频脉冲的慢漂移信号，对比标准随机异质储备池与分组隔离快扰动的去相关储备池，测量脉冲后的慢尺度预测误差与慢节点同步饱和率。若慢尺度误差未显著下降，或因快慢交互减弱导致整体精度恶化，则设想不成立。
最接近的论文（另一人查到）：
- Decoupled echo state networks with lateral inhibition https://experts.mcmaster.ca/display/publication64791
- Modelling and evaluating restricted ESNs on single- and multi-timescale problems https://link.springer.com/article/10.1007/s11047-024-10004-7
- Reservoir Computing with Diverse Timescales for Prediction of Multiscale Dynamics https://arxiv.org/pdf/2108.09446

子题 闭环长期预测：把模型的输出再送回输入，让它自己持续预测下去，例如预测混沌系统。
=== N971 ===
最终目的：帮用储备池做长期趋势推演的工程师，解决调好参数后换个随机网络就突然预测崩溃的难题。若成立，需放弃固定种子调参，改为参数与网络结构联合筛选；若不成立，则可放心沿用单次调参以节省算力。
问题：在混沌系统闭环长期预测中，不同随机种子生成的储备池，其最优超参数组合是否随种子剧烈漂移，从而使单一种子调出的超参数迁移到新实例时失效？
为什么值得问：学界常默认随机连接只带来性能波动，不改变超参数优劣排序，故习惯固定种子调参。但闭环将输出持续反馈给输入，微小误差不断放大，各实例特有的稀疏连接可能决定系统是否发散或落入伪轨迹，使该前提失效。
怎样检验：在洛伦兹系统上对多组随机储备池做超参数网格搜索，对比开环单步与闭环预测的跨种子参数排名相关性，测有效预测时长、崩溃率及单种子最优参数迁移后的时长落差。若闭环下跨种子排名仍高度一致且迁移几乎无损，则设想错。
最接近的论文（另一人查到）：
- Robust Optimization and Validation of Echo State Networks for learning chaotic dynamics https://arxiv.org/pdf/2103.03174v2
- Good and bad predictions: Assessing and improving the replication of chaotic attractors by means of reservoir computing https://arxiv.org/pdf/1907.05639

子题 读出层训练：储备池状态怎样变成输出，包括读出层的形式、训练数据量和训练方法。
=== N881 ===
最终目的：帮做物理储备池硬件的团队解决“前端省电高速，后端仍靠普通电脑做读出”的难题。若简化读出只需少量额外数据就能保住精度，就可去掉电脑、改用廉价硬件读出；若保不住或数据量暴增，就应保留电脑读出。
问题：用仅含少数离散档位的线性读出替代高精度线性读出时，直接按离散档位训练，能否比“先常规训练再取整”用更少训练数据追平高精度读出？
为什么值得问：电脑上的高精度读出常拖慢物理储备池的速度并拉高能耗；但直接训练离散读出在数据有限时究竟比取整省多少数据，尚缺系统检验。
怎样检验：在非线性时间序列预测和语音数字识别上，固定物理储备池，比较高精度线性读出、训练后取整读出、直接离散训练读出，逐步改变训练数据量，测量测试误差及达到同等误差所需数据量。若直接离散训练不比取整省数据，或加大数据仍追不上高精度读出，则设想错误。
最接近的论文（另一人查到）：
- Addressing Limited Weight Resolution in a Fully Optical Neuromorphic Reservoir Computing Readout https://arxiv.org/pdf/1908.02728

子题 输入编码与缩放：外部信号进入储备池前怎样编码、放大或缩小，以及送到哪些节点。
=== N402 ===
最终目的：帮部署储备池计算芯片或传感器的工程师，解决现场信号强弱变化后难调输入参数的难题。若肯定，发一个短脉冲就能自动定好输入缩放与接入范围；若否定，则须加装内部监测接口或靠标注数据试错。
问题：在不读取内部节点状态且无标注数据时，能否仅靠单个测试脉冲的整体输出达峰时间，选出最优的输入缩放倍数与接入节点比例？
为什么值得问：现有调参依赖标注数据搜索或逐节点监测，在黑盒硬件与在线场景下成本过高。若整体达峰时间能稳定反映输入非线性强弱，即可低成本实现免标注自校准。
怎样检验：在多类时序预测任务上，比较按整体脉冲达峰时间选定的缩放倍数与接入比例、固定默认值及验证集网格搜索三组方案，测量测试集误差与调参耗时。若前者误差明显高于网格搜索，或最优达峰时间跨任务无规律，则设想错误。
最接近的论文（另一人查到）：
- Constraints on parameter choices for successful reservoir computing https://arxiv.org/pdf/2206.02575
- Free-Probability Kernels for Zero-Rollout Hyperparameter Selection in Reservoir Computing https://arxiv.org/pdf/2608.20998

子题 闭环长期预测：把模型的输出再送回输入，让它自己持续预测下去，例如预测混沌系统。
=== N801 ===
最终目的：帮助用轻量模型做长期自主预测的工程师（如气候或设备状态推演），解决模型接力预测时突然失控跑偏的难题。若有效，部署时应加装反馈限流器；若无效，则专注改进训练。
问题：在混沌系统的纯闭环预测中，当储备池节点接近饱和时，主动减缓预测输出向输入的反馈注入并暂存差值，待暂存偏差过大时再加速释放，能否显著延长有效预测时间并保持长期统计特性？
为什么值得问：现有闭环预测通常每步将输出全量立即送回输入，一旦误差引发储备池状态饱和，动态记忆便迅速崩塌且难以恢复；主动延后部分反馈能否以轻微滞后换取长期稳定，尚无定论。
怎样检验：在洛伦兹等混沌系统上，对比标准全量反馈、固定缩减反馈与该动态限流反馈，测量有效预测时长、吸引子统计误差及发散率。若有效时长与统计保真度均不优于最优固定缩放，或滞后反致更早失真，则设想错误。
最接近的论文（另一人查到）：
- Stabilizing chaotic dynamical system reproduction in reservoir computing https://arxiv.org/html/2602.11069v1
- Improving the prediction stability of reservoir computing by means of dynamic structural bias https://journals.aps.org/prresearch/pdf/10.1103/5nbr-bqxb
- Structural and dynamical strategies to prevent runaway excitation in reservoir computing https://arxiv.org/html/2603.29597v1

子题 记忆容量：储备池能把过去的输入保留多久、保留多少，以及这与任务需要的关系。
=== N339 ===
最终目的：帮用储备池给长短不一信号分类的工程师减少调参试错。若分段能替代网络记忆，今后只需多分段并用短记忆网络；若不能，就必须把分段数和记忆长度配对调节。
问题：在分段平均读出的变长信号分类中，增加分段数是否会降低任务对储备池记忆容量的最优需求，使最优记忆容量随分段数增加而下降？
为什么值得问：记忆容量通常按单时刻状态衡量，但分段平均会先聚合状态再拼接。分段虽保留了先后顺序，记忆过长却会把前段输入拖尾混入后段，因此读出方式如何改变所需记忆容量尚不明确。
怎样检验：用含不同跨度时序模式的变长分类信号，固定网络规模，调谱半径与输入缩放以改变记忆容量，对比不同分段数下的线性记忆容量和分类错误率，找出最优记忆容量。若分段增加时最优记忆容量不变、反而上升，或错误率与记忆容量无关，则设想错误。
最接近的论文（另一人查到）：
- Optimization and Applications of Echo State Networks with Leaky Integrator Neurons https://www.ai.rug.nl/minds/uploads/leakyESN.pdf
- Reservoir computing approaches for representation and classification of multivariate time series https://arxiv.org/pdf/1803.07870

子题 读出层训练：储备池状态怎样变成输出，包括读出层的形式、训练数据量和训练方法。
=== N947 ===
最终目的：帮缺标注数据的工业监测团队，用极少样本训好预测模型。若成立，先用日常背景信号大幅筛节点再小样本训练；若不成立，继续保留全部节点做常规训练。
问题：标注极少时，仅靠无标注背景信号同时剔除响应过弱与过强的储备池节点、只用少数中等响应节点训练线性读出层，能否比全节点岭回归和稀疏回归需更少样本且精度更高？
为什么值得问：现有节点筛选多依赖标注数据或偏爱高方差节点；对背景信号过度活跃的节点在少样本下反而易淹没稀缺目标特征，但无监督双向预筛能否稳定省样本尚不清楚。
怎样检验：在时序分类与异常检测基准上固定大储备池，对比双向预筛与全节点岭回归、套索回归、随机剪枝及保留高方差节点，在多档极小标注量下测测试误差与样本需求曲线；若双向预筛在各样本量下误差均未低于对照组，则设想错误。
最接近的论文（另一人查到）：
- On the choice of the non-trainable internal weights in random feature maps for forecasting chaotic dynamical systems https://arxiv.org/pdf/2408.03626
- Effective Training Principles of Physical Reservoirs https://arxiv.org/html/2606.10130v1
- SpaRCe: Improved Learning of Reservoir Computing Systems through Sparse Representations https://arxiv.org/pdf/1912.08124

子题 脑电信号应用：用储备池计算处理脑电信号，例如状态分类、事件检测或跨受试者使用。
=== N355 ===
最终目的：帮研发脑电识别设备的工程师，解决设备换人用就认不准的难题。若设想成立，换人使用时就不该盲目分段拼接，而应改用整段平均或先对齐时间；若不成立，则可放心用分段拼接提准。
问题：在跨受试者脑电事件分类中，当不同受试者的响应时刻存在偏移时，把储备池节点状态固定分段取平均再拼接，是否会比整段平均产生更高的跨受试者分类错误率？
为什么值得问：研究者普遍认为分段平均能保留时间顺序、优于整段平均。但不同受试者的脑电反应快慢不一，固定分段会把同类特征切入不同段，使岭回归读出层权重错位，换人测试时可能反而失效。
怎样检验：在多受试者脑电数据上，固定同一储备池与岭回归读出层，比较整段平均、不同段数固定分段拼接和逐时刻输出平均的跨受试者分类错误率，并人为改变响应时间偏移量。若分段拼接错误率始终低于整段平均，且不随偏移增大而反超，则设想有误。
最接近的论文（另一人查到）：
- Assessing the influence of latency variability on EEG classifiers https://scholars.hkbu.edu.hk/en/publications/assessing-the-influence-of-latency-variability-on-eeg-classifiers/
- Learnable Dynamic Temporal Pooling for Time Series Classification https://arxiv.org/pdf/2104.02577
- Reservoir computing approaches for representation and classification of multivariate time series https://ar5iv.arxiv.org/html/1803.07870

子题 闭环长期预测：把模型的输出再送回输入，让它自己持续预测下去，例如预测混沌系统。
=== N397 ===
最终目的：帮用小型储备池预测电网或设备长期走势的工程师，解决遇到罕见或切换状态时突然算崩的难题。若成立，训练应均衡各区误差而非只追日常最准；否则仍最小化全局误差，改靠扩大规模。
问题：在节点受限的储备池闭环预测中，放宽高密度区单步精度、将单步误差均匀分摊到各状态区来训练读出层，能否比全局均方误差最小化更延长不发散时长并更准确保持长期切换规律？
为什么值得问：学界默认最小化全局平均一步误差对闭环预测最优。但状态分布不均且储备池容量有限时，这会把拟合能力集中在高频区而牺牲低频过渡区精度；闭环经过过渡区时误差骤增导致崩溃，原前提失效。
怎样检验：在含稀疏过渡区的多模态混沌系统上，固定同一小型储备池，对比标准岭回归与按状态分区极小化最大单步误差的读出训练；测稳定预测时长、发散率及长期分布与切换误差。若后者未延长稳定时长或恶化长期误差，则设想错。
最接近的论文（另一人查到）：
- Dynamics-Aware Weighting for Deep Learning Forecasts of Chaotic Systems https://arxiv.org/pdf/2608.22277
- Forecasting Chaotic Systems with Very Low Connectivity Reservoir Computers https://ar5iv.labs.arxiv.org/html/1910.00659

子题 储备池拓扑：储备池内部节点怎样连接。常见选择有随机稀疏连接、环形连接、小世界网络，以及取自真实脑连接的网络。
=== N635 ===
最终目的：帮设计工业故障预警和低功耗预测系统的工程师，解决精简网络后易漏报罕见异常的难题。若成立，精简拓扑时应把低频独特节点转接至慢响应支路而非直接删去；若不成立，沿用常规剪枝或固定稀疏连接即可。
问题：精简储备池拓扑时，相比直接删去低活跃连接，将状态与其他节点低相关的低活跃节点迁至多步延迟外围支路，能否在不增加主循环计算量下显著提升罕见突变捕捉能力？
为什么值得问：现有剪枝多按权重或活跃度直接删边，易丢失罕见模式表征；全量保留又加剧状态干扰与算力消耗，按活跃度与冗余度分层重构拓扑的价值尚不明确。
怎样检验：在含罕见突变的时序基准上，对比随机稀疏、常规剪枝与分层延迟拓扑（总边数相当），测常态误差、罕见突变检出率及计算开销；若分层方案检出率未优于常规剪枝或常态误差恶化，则设想错误。
最接近的论文（另一人查到）：
- Rethinking Reservoir Pruning: A Dynamical Perspective for Echo State Networks https://arxiv.org/pdf/2608.04593
- Centrality-Based Pruning for Efficient Echo State Networks https://arxiv.org/pdf/2603.20684
- Memory-Non-Linearity Trade-Off in Distance-Based Delay Networks https://pmc.ncbi.nlm.nih.gov/articles/PMC11672939/

子题 脑电信号应用：用储备池计算处理脑电信号，例如状态分类、事件检测或跨受试者使用。
=== N548 ===
最终目的：帮助便携脑电监测设备研发者简化多通道硬件。若按电极位置依次输入有效，可用简单切换开关替代复杂的多路混合前端；若无效，则必须保留多路同步混合，不必在电极顺序上费力。
问题：用延迟型储备池分类多通道脑电时，在单个延迟周期内按电极空间邻近顺序分时输入各通道，能否借相邻虚拟节点的相互作用，在准确率上超过随机顺序并接近多路同步混合？
为什么值得问：延迟型储备池靠单节点简化硬件，但多通道脑电常需先用掩码同步混合所有通道，加重前端负担。虚拟节点间隔短于响应时间会引发相邻耦合，这或许能自然融合邻近电极信号，但尚无定论。
怎样检验：在相同延迟型储备池与脑电分类任务上，对比按电极邻近顺序分时输入、随机顺序分时输入与多路同步混合输入，测量分类准确率。若邻近顺序不优于随机顺序，或准确率明显低于同步混合，则设想错误。
最接近的论文（另一人查到）：
- Hardware-Friendly Delayed-Feedback Reservoir for Multivariate Time-Series Classification https://arxiv.org/pdf/2504.11981
- Constructing optimized binary masks for reservoir computing with delay systems https://pmc.ncbi.nlm.nih.gov/articles/PMC3887384

子题 闭环长期预测：把模型的输出再送回输入，让它自己持续预测下去，例如预测混沌系统。
=== N171 ===
最终目的：帮用碎片化短数据训练自预测模型的工程师解决“测试前该预热多久”的难题。若延长预热反而变差，人们就不再盲目加长测试预热，而会改让训练与测试预热长度匹配，或调整短段训练方式。
问题：用多段短序列和短冲刷期训练的储备池，在闭环长期预测前延长冲刷期以更充分满足回声状态性质，是否反而会缩短有效预测时长或恶化长期统计保真度？
为什么值得问：学界普遍认为冲刷越长、初始状态影响消除越彻底，闭环预测就越稳。但短段训练为少丢数据而缩短冲刷期时，读出层可能依赖未消退的瞬态状态；测试时拉长冲刷会造成状态分布偏移，闭环反馈会将微小失配放大导致失稳。
怎样检验：在混沌序列闭环预测中，固定短冲刷训练，对比测试时用等长短冲刷与逐步延长的冲刷，并以长冲刷训练作对照；测有效预测时长与长期分布偏差。若延长测试冲刷总能提升或不降低这两项指标，则设想错误。
最接近的论文（另一人查到）：
- Data-driven cold starting of good reservoirs https://arxiv.org/html/2403.10325v1
- Adaptive Reservoir Computing for Multi-Scenario Chaotic System Forecasting https://arxiv.org/html/2605.28145v1

子题 谱半径与工作点：连接矩阵的谱半径等参数决定储备池的动力学处在稳定、临界还是混沌状态，进而影响任务表现。
=== N894 ===
最终目的：帮助做电网负荷或设备预警的工程师，解决数据忽大忽小时预测时准时不准的难题。若成立，调优时应主动关闭易过度响应的活跃节点，而非整体降敏；若不成立，则沿用整体降敏与淘汰弱节点的常规做法。
问题：在输入幅值非平稳的时序预测中，相比调低全局谱半径或剔除低活跃节点，主动剔除部分高活跃储备池节点能否更稳地维持临界工作点并降低误差波动？
为什么值得问：学界普遍认为防失稳应降全局谱半径、精简网络应删弱留强。但突发强输入下，统降谱半径会压损全部模态记忆，而高活跃节点主导最大特征方向、最易诱发混沌震荡；剔除它们或能保住其余子网的临界动态。
怎样检验：在含幅值突变的混沌时序上，对比统降谱半径、剔除低活跃节点与剔除部分高活跃节点，测长期归一化均方根误差、窗口误差方差及局部最大李雅普诺夫指数漂移。若剔除高活跃节点的误差或方差不低于前两者，则设想不成立。
最接近的论文（另一人查到）：
- Reducing network size and improving prediction stability of reservoir computing https://arxiv.org/pdf/2003.03178
- Rethinking Reservoir Pruning: A Dynamical Perspective for Echo State Networks https://arxiv.org/pdf/2608.04593

子题 记忆容量：储备池能把过去的输入保留多久、保留多少，以及这与任务需要的关系。
=== N613 ===
最终目的：帮做设备故障预警的工程师解决“模型记性有限、早期异常易被冲淡”的难题。若答案肯定，设计时应宁可多记普通历史，也别漏掉可疑线索；若否定，就该严格筛选或增大网络规模。
问题：储备池规模固定、仅凭当前输入特征调节泄漏率以延长记忆时，故意放宽阈值（宁可多留普通输入，也不漏掉罕见关键输入）能否比严格阈值提升长依赖任务表现？
为什么值得问：储备池总记忆容量受节点数限制，已有研究多假设各时刻输入均匀衰减。但关键信号罕见且难即时判准，多留无用历史会挤占容量，漏留关键信号代价更大，二者的最优权衡尚不清楚。
怎样检验：在含罕见长延迟关键信号的预测任务中，固定储备池节点数，对比均匀衰减、严格阈值与宽松阈值三种泄漏率策略；测量关键输入保持时长、总记忆容量及预测误差。若宽松阈值因容量挤占导致误差不低于严格阈值或均匀衰减，则设想有误。
最接近的论文（另一人查到）：
- Echo State Transformer: Attention Over Finite Memories https://arxiv.org/pdf/2507.02917
- Learning reservoir dynamics with temporal self-modulation https://www.nature.com/articles/s42005-023-01500-w.pdf

子题 谱半径与工作点：连接矩阵的谱半径等参数决定储备池的动力学处在稳定、临界还是混沌状态，进而影响任务表现。
=== N554 ===
最终目的：帮助研发物理储备池的工程师摆脱反复精密调参的难题。若答案肯定，只需把器件设在稳定区并让计算机多采几个时刻；若否定，就必须继续投入改进硬件的临界状态控制。
问题：将物理储备池工作点设在强稳定区（低等效谱半径）防失稳，同时在读出端拉长多时刻采样窗口以补足记忆，能否在非线性时间序列预测中达到临界工作点的精度并更抗输入幅度波动？
为什么值得问：传统做法要求工作点逼近混沌边缘以兼顾长记忆与非线性，但真实器件在此极易失稳。弄清记忆能否转由多时刻读出分担，可界定临界工作点到底哪些能力不可替代。
怎样检验：在物理储备池实验中对比“临界工作点配短窗口”与“强稳定区配长多时刻窗口”，测时间序列预测与语音数字识别误差、非线性容量及输入漂移下的性能降幅。若后者在输入漂移时误差仍显著更高，或拉长窗口无法缩小预测差距，则设想错误。
最接近的论文（另一人查到）：
- Model-Size Reduction for Reservoir Computing by Concatenating Internal States Through Time https://pdf.arxiv.org/pdf/2006.06218
- Reducing reservoir computer hyperparameter dependence by external timescale tailoring https://arxiv.org/pdf/2307.08603
- Time Shifts to Reduce the Size of Reservoir Computers https://arxiv.org/pdf/2205.02267

子题 闭环长期预测：把模型的输出再送回输入，让它自己持续预测下去，例如预测混沌系统。
=== N400 ===
最终目的：帮做长期极端天气或电网异常推演的工程师，解决模型自主推演时常态准、遇罕见突变却迅速跑偏的难题。若可行，就不必丢弃常态误差大的备选参数，可留作突变接管；若不行，则放弃切换，改用更大网络或实时校正。
问题：闭环长期预测含罕见突变的混沌系统时，保留若干全局误差大、常态不参与反馈的局部读出权重，仅在主读出进入陌生状态区时接管反馈，能否同时提升有效预测时长与长期统计保真度？
为什么值得问：储备池闭环预测用单一全局读出会忽略罕见片段，用多读出平均会模糊轨道、破坏长期吸引子分布。留存不干扰常态的局部读出并在突变时启用，能否兼顾常态精度与突变跟踪尚无定论。
怎样检验：在含状态切换的混沌基准上，对比本方法、单一全局读出与多读出平均，测有效预测时间、长期分布误差和突变捕捉率。若切换引发轨道发散，或三项指标均未显著优于基线，则设想错误。
最接近的论文（另一人查到）：
- Attention-Enhanced Reservoir Computing as a Multiple Dynamical System Approximator https://arxiv.org/html/2505.05852v2
- Self-Organizing Multiple Readouts for Reservoir Computing https://doaj.org/article/184ddb2b4a6c4e24b4a14b206a8a64a3
- Improving the prediction stability of reservoir computing by means of dynamic structural bias https://journals.aps.org/prresearch/pdf/10.1103/5nbr-bqxb

子题 脑电信号应用：用储备池计算处理脑电信号，例如状态分类、事件检测或跨受试者使用。
=== N868 ===
最终目的：帮脑电监测设备研发者解决突发强干扰把系统冲乱、导致后续误判的难题。若有效，工程上只需加轻量缓存控速，省去复杂去噪；若无效，仍须依赖前端滤波或重训模型。
问题：在脑电事件检测中，增设短时缓存动态调节储备池输入速率——状态近饱和时减速，缓存快满时加速放行——能否以微小延迟换取更短的饱和恢复时间与更低误判率？
为什么值得问：传统储备池按固定节拍即时输入，脑电突发高幅信号易使节点深度饱和并破坏短期记忆。现有改进多调权重或削弱输入幅度，少有研究通过可控延迟等待来维持储备池稳态。
怎样检验：在含突发伪迹的脑电任务上，用同一储备池对比动态控速、固定速率直入和固定输入衰减，测干扰后窗口的F1、状态恢复步数及平均延迟。若F1无提升，或延迟超限时仍出现饱和，则设想不成立。
最接近的论文（另一人查到）：
- Time Warping Invariant Echo State Networks https://www.ai.rug.nl/minds/uploads/techreport2.pdf
- Structural and dynamical strategies to prevent runaway excitation in reservoir computing https://arxiv.org/html/2603.29597v1
- 储备池计算实时检测大鼠癫痫发作（core.ac.uk 55802863） https://core.ac.uk/download/55802863.pdf

子题 多时间尺度：信号同时含有快变化和慢变化时，储备池怎样兼顾两者。
=== N276 ===
最终目的：帮做设备监测或气象预警的工程师，解决同时预测长期趋势与突发波动顾此失彼的难题。若证实有效，可只在输入前加暂存调节而不必重写核心算法；否则仍应坚持即时输入并改进核心结构。
问题：面对含突发强快变的多时间尺度信号，在输入端加有界缓冲并按储备池饱和度放缓注入（缓冲将满时加速释放），能否比即时输入降低快慢双尺度综合预测误差？
为什么值得问：学界默认输入须每步即时全量注入。但突发强快变信号易使储备池非线性饱和，冲毁慢记忆且恢复极慢；暂存输入虽有延迟，却可能保住慢记忆并降整体误差。
怎样检验：在快慢混合预测任务上，对比该动态缓冲注入与即时输入、多漏率储备池，测快慢两尺度的归一化均方根误差及节点饱和率。若综合误差未优于即时输入，或被固定缩小输入权重超越，则设想错误。
最接近的论文（另一人查到）：
- Optimization and Applications of Echo State Networks with Leaky Integrator Neurons https://www.ai.rug.nl/minds/uploads/leakyESN.pdf
- Reservoir Computing with Diverse Timescales for Prediction of Multiscale Dynamics https://arxiv.org/pdf/2108.09446
