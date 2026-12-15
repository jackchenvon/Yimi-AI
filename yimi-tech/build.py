# -*- coding: utf-8 -*-
"""Generate a portable, buildless five-page corporate website."""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'
SERVICES = [
 dict(id='systems', name='智能系统设计', en='INTELLIGENT SYSTEMS', icon='<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="26" y="6" width="12" height="12" rx="2"/><rect x="16" y="28" width="12" height="12" rx="2"/><path d="M12 18v5h20v-5M22 23v5"/>', desc='从应用需求出发，梳理系统架构与软硬件接口，连接感知、决策与执行。', items=['应用场景与系统需求分析','智能系统架构与模块划分','软硬件接口及数据流设计'], delivery='需求规格、系统架构方案、接口定义与验证规划'),
 dict(id='algorithms', name='AI 算法设计', en='AI ALGORITHMS', icon='<circle cx="22" cy="22" r="6"/><circle cx="8" cy="9" r="3"/><circle cx="36" cy="9" r="3"/><circle cx="8" cy="35" r="3"/><circle cx="36" cy="35" r="3"/><path d="m10 11 8 7m8 0 8-7M10 33l8-7m8 0 8 7M11 9h22M8 12v20m28-20v20M11 35h22"/>', desc='面向汽车与机器人场景，开展感知、预测、规划与控制相关算法设计。', items=['环境感知与多源信息融合','行为预测与运动规划','机器人任务策略与控制算法'], delivery='算法方案、原型实现、评估指标与实验分析'),
 dict(id='training', name='模型训练', en='MODEL TRAINING', icon='<path d="m22 4 17 9-17 9L5 13Zm-17 17 17 9 17-9M5 29l17 10 17-10"/><path d="M22 22v17"/>', desc='围绕具体任务组织训练与迭代，让模型能力与应用目标保持一致。', items=['模型选型、训练与微调','训练流程及实验配置管理','模型评估、误差分析与迭代'], delivery='训练配置、模型产物、评估报告与迭代建议'),
 dict(id='data', name='训练数据处理', en='TRAINING DATA', icon='<ellipse cx="22" cy="9" rx="15" ry="6"/><path d="M7 9v25c0 8 30 8 30 0V9M7 21c0 8 30 8 30 0"/><path d="m16 28 4 4 8-8"/>', desc='把原始数据转化为可用于训练与评估的数据，关注质量、一致性与可追溯性。', items=['数据清洗、筛选与结构化','标注规范与数据质量检查','训练、验证和测试数据集组织'], delivery='数据规范、处理流程、质量分析与数据集划分'),
 dict(id='driving', name='智能驾驶仿真', en='DRIVING SIMULATION', icon='<path d="m9 25 4-12h18l4 12M6 25h32v12H6ZM10 37v4m24-4v4M10 29h5m14 0h5M18 4h8M22 4v9"/>', desc='通过道路、交通参与者与传感器场景构建，支持智能驾驶算法的仿真验证。', items=['道路与交通场景构建','传感器及交通参与者配置','场景测试、结果分析与问题回溯'], delivery='仿真场景、测试配置、验证结果与分析报告'),
 dict(id='robotics', name='机器人仿真', en='ROBOTICS SIMULATION', icon='<path d="M10 39h25M15 39v-7h15v7M22 32l-8-13 10-11 12 10-9 9"/><circle cx="14" cy="19" r="4"/><circle cx="24" cy="8" r="4"/><path d="m34 17 5 5-4 7-5-2m-3 0-5-4"/>', desc='在虚拟环境中组织机器人任务与交互，探索策略、运动和系统行为。', items=['机器人与任务环境建模','运动策略与交互任务仿真','训练环境构建与策略验证'], delivery='机器人场景、任务配置、仿真评估与验证建议'),
 dict(id='safety', name='AI 安全', en='AI SAFETY', icon='<path d="M22 5 37 11v10c0 9-7 15-15 19-8-4-15-10-15-19V11Z"/><path d="m15 22 5 5 9-10"/>', desc='面向智能驾驶与具身智能，设计分层安全机制，明确系统边界、风险监测与异常处置策略。', items=['多级安全系统与快慢双系统设计','最小安全单元与安全模型设计','安全策略与场景验证'], delivery='安全架构方案、策略设计与验证建议')
]

def icon(s):
    return '<div class="icon" aria-hidden="true"><svg viewBox="0 0 44 44">'+s['icon']+'</svg></div>'

SERVICE_TAGS = {
    'algorithms': ('算法架构设计', '算法选择', '算法优化', '主流算法pipeline复现'),
    'safety': ('多级安全系统', '快慢双系统', '最小安全单元', '安全模型', '安全策略'),
    'data': ('数据智能筛选', '数据重构', '数据分类', '大模型训练数据合成', '仿真数据生成'),
    'training': ('VLM模型', '世界模型', '记忆模型', 'Agent harness', '强化学习', 'RSI自进化'),
    'systems': ('智能体架构设计', '记忆系统设计', '多智能体架构设计', 'skill和任务流设计'),
}

def service_tags(service):
    tags = SERVICE_TAGS.get(service['id'])
    if not tags:
        return ''
    labels = ''.join(f'<span class="tag">{escape(label)}</span>' for label in tags)
    name = escape(service['name'])
    return f'<div class="service-tags" aria-label="{name}方向">{labels}</div>'

NAV = [('index', '首页'), ('services', '技术与服务'), ('showcase', '演示中心'), ('about', '关于依米'), ('contact', '联系我们')]

def header(page):
    links=''.join(f'<a href="{p}.html"'+(' aria-current="page"' if p==page else '')+(' class="contact-link"' if p=='contact' else '')+f'>{n}</a>' for p,n in NAV)
    brand_label = '依米科技：面向汽车与机器人前瞻AI'
    return f'''<a class="skip" href="#main">跳到正文</a><header class="header"><div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="YIMI Tech 首页"><img src="assets/yimi-logo.png" alt="YIMI Tech" width="87" height="70"><div class="brand-name">{brand_label}<span>AUTOMOTIVE & ROBOTICS AI</span></div></a>
    <button class="menu" aria-expanded="false" aria-controls="main-nav">菜单</button><nav class="nav" id="main-nav" aria-label="主导航">{links}</nav></div></header>'''

def footer(page):
    brand_label = '依米未来汽车科技有限公司' if page == 'index' else '依米科技：面向汽车与机器人前瞻AI'
    return f'''<footer class="footer"><div class="wrap"><div class="footer-top"><div class="footer-brand"><img src="assets/yimi-logo.png" alt="YIMI Tech" width="80" height="64"><div><b>{brand_label}</b><p>连接数字智能与物理世界</p></div></div><div><h3>探索依米</h3><a href="services.html">技术与服务</a><a href="showcase.html">演示中心</a><a href="about.html">关于我们</a></div><div><h3>业务合作</h3><a href="contact.html">联系 YIMI Tech</a><span class="pending" data-contact="email">商务邮箱待更新</span><a href="contact.html#brief">整理合作需求</a></div></div><div class="footer-bottom"><span>© <span data-year>2026</span> YIMI Tech · {brand_label}</span><span>AUTOMOTIVE · ROBOTICS · ARTIFICIAL INTELLIGENCE</span></div></div></footer>'''

def cta():
    return '''<section class="cta"><div class="wrap cta-inner"><div><h2>让下一个智能想法，开始落地。</h2><p>从技术交流开始，一起探索汽车与机器人的更多可能。</p></div><a href="contact.html" class="btn">与我们交流</a></div></section>'''

def pagehero(page, en, title, desc):
    return f'''<section class="page-hero"><div class="wrap"><div class="breadcrumb"><a href="index.html">首页</a> / {dict(NAV)[page]}</div><div class="eyebrow light">{en}</div><h1>{title}</h1><p>{desc}</p></div></section>'''

def cards():
    return ''.join(f'''<article class="cap-card">{icon(s)}<h3>{s['name']}</h3><div class="en-label">{s['en']}</div><p>{s['desc']}</p>{service_tags(s)}<a href="services.html#{s['id']}" class="text-link" aria-label="了解{s['name']}">了解详情</a></article>''' for s in SERVICES)

HOME = '''<section class="hero"><div class="wrap hero-inner"><div class="hero-copy"><div class="eyebrow light">AUTOMOTIVE × ROBOTICS × AI</div><h1>让 AI 走出模型，<br><span>进入真实世界。</span></h1><p>专注汽车与机器人的 AI 技术。<br>从智能系统设计、数据与模型训练，到仿真验证，<br>连接智能应用的每一个关键环节。</p><div class="actions"><a class="btn light" href="services.html">探索我们的技术</a><a class="btn outline" href="showcase.html">体验在线演示</a></div></div><img class="hero-visual" src="assets/scene.svg" alt="汽车与机械臂连接于数字仿真环境的概念插画" width="900" height="760"></div><div class="wrap hero-bottom"><span>依米科技：面向汽车与机器人前瞻AI</span><span>INTELLIGENCE IN MOTION</span></div></section>
<section class="section"><div class="wrap intro-row"><div><div class="eyebrow">INTELLIGENCE MEETS THE REAL WORLD</div><h2>连接数字智能<br>与物理世界</h2></div><div><p>汽车与机器人正在成为 AI 进入真实世界的重要载体。依米未来汽车科技围绕这两个领域，开展智能系统、算法、数据、模型训练与仿真相关技术业务。</p><div class="intro-tags"><span class="tag">汽车智能化</span><span class="tag">机器人 AI</span><span class="tag">训练与仿真</span></div></div></div></section>
<section class="section soft"><div class="wrap"><div class="section-head"><div><div class="eyebrow">OUR CAPABILITIES</div><h2 class="section-title">从系统到场景，<br>构建智能技术的完整链路。</h2></div><p>围绕实际应用需求，将系统设计、算法研发、数据处理、模型训练与仿真验证衔接起来。</p></div><div class="cap-grid">''' + cards() + '''</div></div></section>
<section class="section dark"><div class="wrap"><div class="section-head"><div><div class="eyebrow light">TWO DOMAINS. ONE INTELLIGENT FUTURE.</div><h2 class="section-title">两大领域，共同的智能未来。</h2></div><p>以汽车和机器人为应用方向，在虚拟环境中探索，在真实需求中迭代。</p></div><div class="solution-grid"><article class="solution"><div class="solution-art"><video controls playsinline preload="none" poster="assets/autonomous-driving-poster.jpg" aria-label="智能驾驶场景演示"><source src="assets/autonomous-driving.mp4" type="video/mp4"><a href="assets/autonomous-driving.mp4">打开智能驾驶视频</a></video></div><div class="solution-copy"><div class="eyebrow light">AUTOMOTIVE AI</div><h3>让汽车更好地理解与行动</h3><p>围绕感知、预测、规划与控制，结合数据和场景仿真，支持智能驾驶系统的设计与验证。</p><a class="text-link" href="services.html#driving">探索智能驾驶业务</a></div></article><article class="solution"><div class="solution-art robot"><video controls playsinline preload="metadata" aria-label="机器人任务演示"><source src="assets/parcel-dog-full-test.mp4" type="video/mp4"><a href="assets/parcel-dog-full-test.mp4">打开机器人任务视频</a></video></div><div class="solution-copy"><div class="eyebrow light">ROBOTICS AI</div><h3>让机器人连接任务与环境</h3><p>围绕机器人任务策略、运动与环境交互，开展算法设计、训练环境构建和仿真验证。</p><a class="text-link" href="services.html#robotics">探索机器人业务</a></div></article></div></div></section>
<section class="section soft"><div class="wrap demo-feature"><div><div class="eyebrow">EXPLORE IN YOUR BROWSER</div><h2 class="section-title">看见智能，<br>也能亲手探索。</h2><p>进入演示中心，切换驾驶场景或调整机器人目标。</p><p class="demo-note">当前为交互概念演示，非真实项目结果。企业项目影像将另行更新。</p><a class="btn" href="showcase.html">进入演示中心</a></div><div class="mini-scene"><canvas id="home-demo" aria-label="智能驾驶场景概念动画"></canvas><div class="scene-caption"><span>DRIVING SIMULATION</span><span>概念可视化</span></div></div></div></section>
<section class="section"><div class="wrap about-teaser"><div class="brand-art"><img src="assets/yimi-logo.png" alt="YIMI Tech 品牌 Logo" width="180" height="144"><small>INTELLIGENCE IN MOTION</small></div><div><div class="eyebrow">ABOUT YIMI TECH</div><h2 class="section-title">依米未来，<br>关注智能技术的下一步。</h2><p>依米未来汽车科技有限公司以汽车与机器人 AI 为业务方向，关注从系统方案到模型、数据和仿真之间的协同。</p><p>我们期待与汽车、机器人及相关领域的伙伴交流，一起探索具体场景中的技术需求。</p><a class="text-link" href="about.html">了解依米未来</a></div></div></section>''' + cta()

def services():
    out=pagehero('services','TECHNOLOGY & SERVICES','让技术环环相扣。','从应用需求出发，围绕系统、算法、数据、模型与仿真，讨论适合项目阶段的技术路径与协作范围。')
    out+='<nav class="subnav" aria-label="业务目录"><div class="wrap">'+''.join(f'<a href="#{s["id"]}">{s["name"]}</a>' for s in SERVICES)+'</div></nav><section class="section"><div class="wrap">'
    for s in SERVICES:
        diagram = ''
        if s['id'] == 'algorithms':
            diagram = '<figure class="algorithm-diagram"><a href="assets/ai-algorithm-architecture.png" aria-label="查看 AI 算法架构原图"><img src="assets/ai-algorithm-architecture.png" alt="从多模态融合、VLM 与运控模块，到执行控制、安全模型和执行器的算法架构图" loading="lazy"></a><figcaption>AI 算法架构示意</figcaption></figure>'
        elif s['id'] == 'systems':
            diagram = '<figure class="algorithm-diagram"><a href="assets/intelligent-system-design.png" aria-label="查看智能系统架构原图"><img src="assets/intelligent-system-design.png" alt="多模态输入经认知大脑与行动小脑，控制机械臂和汽车等系统" width="532" height="126" loading="lazy"></a><figcaption>智能系统架构示意</figcaption></figure>'
        elif s['id'] == 'training':
            diagram = '<figure class="algorithm-diagram"><a href="assets/model-training-results.png" aria-label="查看模型训练与验证结果原图"><img src="assets/model-training-results.png" alt="三轮微调的训练损失曲线，以及微调前后验证集深度误差对比" loading="lazy"></a><figcaption>模型训练与验证结果</figcaption></figure>'
        elif s['id'] == 'driving':
            diagram = '<figure class="algorithm-diagram"><a href="assets/driving-simulation-scenarios.png" aria-label="查看智能驾驶仿真场景原图"><img src="assets/driving-simulation-scenarios.png" alt="六类智能驾驶仿真场景，包括无保护转弯、密集车辆交互、行人横穿、变道、上下客区和跟车" width="1198" height="485" loading="lazy"></a><figcaption>智能驾驶仿真场景示例</figcaption></figure>'
        elif s['id'] == 'robotics':
            diagram = '<figure class="algorithm-diagram"><a href="assets/robotics-simulation.png" aria-label="查看机器人仓库仿真原图"><img src="assets/robotics-simulation.png" alt="三维仓库仿真、前视 VLM 输入、Qwen 场景认知和激光点云生成的 BEV 占据地图" width="1055" height="480" loading="lazy"></a><figcaption>机器人仓库仿真与场景认知</figcaption></figure>'
        elif s['id'] == 'safety':
            diagram = '<figure class="algorithm-diagram"><a href="assets/ai-safety-architecture.svg" aria-label="查看 AI 多级安全架构原图"><img src="assets/ai-safety-architecture.svg" alt="主模型、备份模型、安全模型与最小安全模型，以及安全规则、风险预测、失效监测和人机共驾" width="680" height="370" loading="lazy"></a><figcaption>AI 多级安全架构示意</figcaption></figure>'
        out+=f'''<article class="service-row" id="{s['id']}"><div class="service-heading">{icon(s)}<div class="eyebrow">{s['en']}</div><h2>{s['name']}</h2><p>{s['desc']}</p>{service_tags(s)}<a href="contact.html?topic={s['id']}#brief" class="text-link">交流相关需求</a>{diagram}</div><div class="service-detail"><h3>技术方向</h3><ul>{''.join('<li>'+x+'</li>' for x in s['items'])}</ul><h3>可讨论的协作产出</h3><p>{s['delivery']}。具体内容依据项目目标与范围确定。</p></div></article>'''
    out+='</div></section><section class="section soft"><div class="wrap"><div class="eyebrow">HOW WE COLLABORATE</div><h2 class="section-title">从清晰的问题开始。</h2><p>先对齐场景与目标，再明确技术路径、协作范围和验证方式。</p><div class="workflow">'
    for name,desc in [('需求交流','了解应用场景、当前阶段、已有基础与目标约束。'),('方案讨论','明确系统边界、技术路线与阶段性产出。'),('研发与迭代','围绕数据、算法、模型和环境开展协作。'),('验证与复盘','根据约定指标检查结果，梳理下一阶段改进方向。')]:
        out+=f'<div><h3>{name}</h3><p>{desc}</p></div>'
    return out+'</div></div></section>'+cta()

SHOWCASE = pagehero('showcase','DEMO & VISUALIZATION','从虚拟到现实，落地空间智能','探索VLA、世界模型端到端智能驾驶与具身智能算法开发与仿真环境构建')+'''
<section class="section"><div class="wrap"><div class="demo-tabs" role="tablist" aria-label="演示类型"><button id="tab-driving" role="tab" aria-selected="true" aria-controls="driving-demo-film" data-demo="driving">智能驾驶仿真</button><button id="tab-robotics" role="tab" aria-selected="false" tabindex="-1" aria-controls="robot-demo-film" data-demo="robotics">机器人仿真</button></div><div class="demo-layout" role="tabpanel" hidden id="demo-panel" aria-labelledby="tab-driving"><div class="demo-stage"><span class="demo-badge">交互概念演示 · 非项目实测</span><canvas id="interactive-demo" aria-label="智能驾驶与机器人的交互概念演示"></canvas></div><div class="demo-side"><div class="eyebrow light" id="demo-en">DRIVING SIMULATION</div><h2 id="demo-title">智能驾驶场景</h2><p id="demo-desc">观察车辆沿道路行驶，切换道路场景，体验仿真场景的组织方式。</p><label for="scene-select" id="scene-label">场景类型</label><select id="scene-select"><option value="urban">城市道路</option><option value="highway">高速道路</option><option value="rain">雨天道路</option></select><label for="demo-range" id="range-label">动画速度 <output id="range-value">50%</output></label><input id="demo-range" type="range" min="0" max="100" value="50"><button class="btn outline" id="pause-demo" aria-pressed="false">暂停动画</button></div></div><section class="robot-demo-film" id="driving-demo-film" role="tabpanel" aria-labelledby="tab-driving"><h3>智能驾驶 VLM 技术演示</h3><video controls playsinline preload="none" poster="assets/at-vlm-product-poster.jpg" aria-label="智能驾驶 VLM 技术演示"><source src="assets/at-vlm-product-film.mp4" type="video/mp4"></video></section><section class="robot-demo-film" id="robot-demo-film" role="tabpanel" aria-labelledby="tab-robotics" hidden><h3 id="robot-demo-film-title">多配送机器人协同作业任务</h3><video controls playsinline preload="none" poster="assets/multi-delivery-poster.jpg" aria-label="多配送机器人协同作业任务"><source src="assets/multi-delivery-robots.mp4" type="video/mp4"></video></section><p class="demo-note" id="interactive-demo-note" hidden>演示在浏览器中运行，使用程序生成的示意图形，不调用真实车辆或机器人。调整参数仅改变可视化效果。</p><div class="explain-grid"><article><h3>场景是验证的起点</h3><p>道路、参与者与环境条件共同构成智能驾驶仿真场景。这里以简化动画展示场景切换。</p></article><article><h3>任务连接策略与动作</h3><p>机器人演示用二维机械臂追踪目标，直观展示目标位置与关节姿态之间的联系。</p></article></div></div></section>
<section class="section soft"><div class="wrap"><div class="section-head"><div><div class="eyebrow">PROJECT FILMS</div><h2 class="section-title">项目影像与技术演示</h2></div><p>观看智能驾驶场景认知、消防机器人协同作业和机器人导航仿真。</p></div><div class="video-grid">'''+''.join(f'''<article class="video-card" data-video="{k}"><div class="video-poster"><img src="assets/scene.svg" alt="{title}概念插画，非项目实拍" width="900" height="760" loading="lazy"><span>企业视频待更新</span></div><div class="video-card-content"><h3>{title}</h3><p>{desc}</p></div></article>''' for k,title,desc in [('driving','智能驾驶场景认知任务','观看道路场景中的驾驶决策与环境分析演示。'),('robotics','多消防机器人协同作业任务','观看多台消防机器人协同作业的仿真录像。'),('data','机器人BEV与导航仿真','观看机器人鸟瞰视图（BEV）与导航仿真演示。')])+'''</div></div></section>'''+cta()

ABOUT = pagehero('about','ABOUT YIMI TECH','面向物理世界的智能未来。','依米科技：面向汽车与机器人前瞻AI')+'''
<section class="section"><div class="wrap about-lead"><div><div class="eyebrow">WHO WE ARE</div><h2 class="section-title">专注汽车与机器人 AI。</h2><p>依米科技围绕汽车与机器人领域开展 AI 技术业务，涵盖智能系统设计、AI 算法设计、模型训练、训练数据处理、智能驾驶仿真、机器人仿真与 AI 安全。</p><p>我们关注技术环节之间的联系：系统需求如何指导算法，数据如何支撑模型，仿真又如何帮助理解系统在不同场景中的行为。</p><p>以实际问题为起点，围绕明确的目标，探索从技术方案到场景验证的协作方式。</p></div><div class="about-film"><video controls playsinline preload="none" poster="assets/yimi-intro-poster.jpg" width="960" height="540" aria-label="依米科技品牌介绍短片"><source src="assets/yimi-intro.mp4" type="video/mp4"><a href="assets/yimi-intro.mp4">查看品牌介绍短片</a></video></div></div></section>
<section class="section soft"><div class="wrap"><div class="eyebrow">OUR APPROACH</div><h2 class="section-title">关注技术，也关注技术的连接。</h2><div class="principles"><article class="principle"><h3>从场景出发</h3><p>理解应用目标、系统约束与项目阶段，让技术讨论有清晰的问题边界。</p></article><article class="principle"><h3>让链路协同</h3><p>把系统、算法、模型、数据和仿真放在同一条技术链路中思考。</p></article><article class="principle"><h3>以验证促迭代</h3><p>关注可讨论的评价方式，通过实验、仿真和分析帮助理解结果与问题。</p></article></div></div></section>
<section class="section dark"><div class="wrap"><div class="eyebrow light">AREAS OF FOCUS</div><h2 class="section-title">连接汽车、机器人与 AI。</h2><div class="scope-list"><article><h3>汽车智能化</h3><p>围绕智能驾驶相关系统设计、算法、训练数据与场景仿真展开技术交流与协作。</p></article><article><h3>机器人智能化</h3><p>围绕机器人任务、运动策略、模型训练和虚拟环境验证探索技术应用。</p></article></div><div class="actions"><a href="services.html" class="btn light">了解技术业务</a><a href="showcase.html" class="btn outline">探索演示中心</a></div></div></section>'''+cta()

CONTACT = pagehero('contact','LET’S BUILD WHAT’S NEXT','从一次交流，开始合作。','欢迎围绕汽车、机器人及 AI 相关技术需求与我们交流。清晰的场景、目标与现有基础，有助于开启有效讨论。')+'''
<section class="section"><div class="wrap contact-grid"><div><div class="eyebrow">CONTACT YIMI TECH</div><h2 class="section-title">依米科技：<br>面向汽车与机器人前瞻AI</h2><p>汽车与机器人 AI 技术业务交流</p><div class="contact-list"><div class="contact-item"><span>商务邮箱 / EMAIL</span><strong class="missing" data-contact="email">待补充公开邮箱</strong></div><div class="contact-item"><span>联系电话 / TELEPHONE</span><strong class="missing" data-contact="phone">待补充公开电话</strong></div><div class="contact-item"><span>公司地址 / ADDRESS</span><strong class="missing" data-contact="address">待补充办公地址</strong></div><div class="contact-item"><span>商务微信 / WECHAT</span><strong class="missing" data-contact="wechat">待补充商务微信</strong></div></div></div><form class="contact-form" id="brief"><h2>整理您的合作需求</h2><p>填写后可下载需求摘要；公开邮箱更新后，也可通过邮件发送。</p><div class="fields"><div class="field"><label for="name">您的称呼 *</label><input id="name" name="name" autocomplete="name" required maxlength="80" placeholder="如何称呼您"></div><div class="field"><label for="company">公司 / 机构</label><input id="company" name="company" autocomplete="organization" maxlength="160" placeholder="公司或机构名称"></div><div class="field"><label for="email">联系邮箱 *</label><input id="email" name="email" type="email" autocomplete="email" required maxlength="180" placeholder="便于后续联系"></div><div class="field"><label for="topic">合作方向</label><select id="topic" name="topic"><option value="systems">智能系统设计</option><option value="algorithms">AI 算法设计</option><option value="training">模型训练</option><option value="data">训练数据处理</option><option value="driving">智能驾驶仿真</option><option value="robotics">机器人仿真</option><option value="safety">AI 安全</option><option value="other">其他合作</option></select></div><div class="field full"><label for="message">需求描述 *</label><textarea id="message" name="message" required maxlength="5000" placeholder="请简单介绍应用场景、项目阶段与希望解决的问题。"></textarea></div></div><button type="submit" class="btn">下载需求摘要</button><a class="btn white" id="email-brief" hidden>用邮件发送</a><p class="form-note">此表单仅在您的浏览器中生成文档，不会自动提交或保存个人信息。下载摘要后，请通过已确认的商务渠道联系。</p><div class="form-status" role="status" id="form-status"></div></form></div></section>'''

PAGES = {'index':('YIMI Tech · 依米未来汽车科技 | 汽车与机器人 AI',HOME), 'services':('技术与服务 | YIMI Tech',services()), 'showcase':('演示中心 | YIMI Tech',SHOWCASE), 'about':('关于依米 | YIMI Tech',ABOUT), 'contact':('联系我们 | YIMI Tech',CONTACT)}
DESCS = {'index':'依米未来汽车科技有限公司专注汽车与机器人 AI 业务，涵盖智能系统设计、AI 算法设计、模型训练、训练数据处理、智能驾驶仿真、机器人仿真与 AI 安全。','services':'了解 YIMI Tech 在系统设计、AI 算法、模型训练、训练数据处理、智能驾驶及机器人仿真方面的业务方向。','showcase':'探索 YIMI Tech 汽车与机器人交互概念演示，以及企业图片与视频展示。','about':'了解依米科技的业务方向与技术协作思路。','contact':'联系依米科技，交流汽车、机器人及 AI 技术合作需求。'}
for page,(title,content) in PAGES.items():
    html=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#100d15"><title>{escape(title)}</title><meta name="description" content="{escape(DESCS[page])}"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(DESCS[page])}"><meta property="og:type" content="website"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/style.css"><script src="config.js" defer></script><script src="assets/app.js" defer></script></head><body data-page="{page}">{header(page)}<main id="main">{content}</main>{footer(page)}</body></html>'''
    (DIST / f'{page}.html').write_text(html,encoding='utf-8')
print('Generated five pages in',DIST)
