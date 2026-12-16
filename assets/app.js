'use strict';
(() => {
  const $ = (s) => document.querySelector(s);
  const config = window.YIMI_CONFIG || {};
  const menu = $('.menu');
  menu?.addEventListener('click', () => {
    const open = menu.getAttribute('aria-expanded') !== 'true';
    menu.setAttribute('aria-expanded', String(open));
    $('.nav').classList.toggle('open', open);
    menu.textContent = open ? '关闭' : '菜单';
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && menu?.getAttribute('aria-expanded') === 'true') {
      menu.click(); menu.focus();
    }
  });
  document.querySelectorAll('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
  for (const key of ['email', 'phone', 'address', 'wechat']) {
    document.querySelectorAll(`[data-contact="${key}"]`).forEach(el => {
      if (!config[key]) {
        (el.closest('.contact-item') || el).hidden = true;
        return;
      }
      el.classList.remove('missing');
      if (key === 'email' || key === 'phone') {
        const link = document.createElement('a');
        link.href = (key === 'email' ? 'mailto:' : 'tel:') + config[key];
        link.textContent = config[key]; el.replaceChildren(link);
      } else el.textContent = config[key];
    });
  }
  for (const card of document.querySelectorAll('[data-video]')) {
    const src = config.videos?.[card.dataset.video];
    if (!src) continue;
    const video = document.createElement('video');
    video.controls = true; video.playsInline = true; video.preload = 'metadata';
    video.poster = config.posters?.[card.dataset.video] || 'assets/scene.svg';
    video.src = src;
    video.setAttribute('aria-label', card.querySelector('h3').textContent);
    const fallback = document.createElement('a');
    fallback.href = src; fallback.textContent = '打开演示视频'; video.append(fallback);
    card.querySelector('.video-poster').replaceWith(video);
  }
  const form = $('#brief');
  if (form) {
    const topic = new URLSearchParams(location.search).get('topic');
    if ([...form.elements.topic.options].some(o => o.value === topic)) form.elements.topic.value = topic;
    let lastUrl;
    form.addEventListener('submit', e => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      const d = new FormData(form);
      const direction = form.elements.topic.selectedOptions[0].textContent;
      const text = `YIMI Tech 合作需求\n\n称呼：${d.get('name')}\n公司 / 机构：${d.get('company') || '未填写'}\n联系邮箱：${d.get('email')}\n合作方向：${direction}\n\n需求描述：\n${d.get('message')}\n`;
      if (lastUrl) URL.revokeObjectURL(lastUrl);
      lastUrl = URL.createObjectURL(new Blob(['\uFEFF' + text], {type: 'text/plain;charset=utf-8'}));
      const a = document.createElement('a');
      a.href = lastUrl; a.download = 'YIMI-Tech-合作需求.txt'; document.body.append(a); a.click(); a.remove();
      const mail = $('#email-brief');
      if (config.email) {
        mail.hidden = false;
        mail.href = `mailto:${encodeURIComponent(config.email)}?subject=${encodeURIComponent('技术合作需求 · '+direction)}&body=${encodeURIComponent(text)}`;
      }
      $('#form-status').textContent = '需求摘要已生成并发起下载。内容尚未发送，请通过已确认的商务渠道联系。';
    });
    form.addEventListener('input', () => { $('#email-brief').hidden = true; $('#form-status').textContent = ''; });
    window.addEventListener('pagehide', () => { if (lastUrl) URL.revokeObjectURL(lastUrl); });
  }

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function createScene(canvas, main = false) {
    if (!canvas) return null;
    const ctx = canvas.getContext('2d');
    if (!ctx) return null;
    const state = { mode:'driving', scene:'urban', value:50, paused:reduced, time:0, visible:true };
    let width = 600, height = 400, last = 0;
    const resize = () => {
      const b = canvas.getBoundingClientRect();
      width = b.width; height = b.height;
      const ratio = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.round(width * ratio); canvas.height = Math.round(height * ratio);
      ctx.setTransform(ratio, 0, 0, ratio, 0, 0); draw();
    };
    const line = (x1,y1,x2,y2,color='#59456d',lw=1) => {ctx.strokeStyle=color;ctx.lineWidth=lw;ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();};
    const rect = (x,y,w,h,color) => {ctx.fillStyle=color;ctx.fillRect(x,y,w,h);};
    const circle = (x,y,r,color) => {ctx.fillStyle=color;ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);ctx.fill();};
    const text = (s,x,y,color='#b79cc9',size=11) => {ctx.fillStyle=color;ctx.font=`${size}px system-ui, sans-serif`;ctx.fillText(s,x,y);};
    function background() {
      rect(0,0,width,height,'#14111d');
      const glow=ctx.createRadialGradient(width*.55,height*.48,5,width*.55,height*.48,width*.7);
      glow.addColorStop(0,'#33203d');glow.addColorStop(1,'#14111d');ctx.fillStyle=glow;ctx.fillRect(0,0,width,height);
      for(let x=0;x<width;x+=36) line(x,0,x,height,'#bca0d009');
      for(let y=0;y<height;y+=36) line(0,y,width,y,'#bca0d009');
    }
    function driving() {
      const cx=width*.5, top=height*.22, bottom=height*1.14;
      const project = (lane,z) => [cx+lane*(width*.035+z*width*.38), top+(bottom-top)*z*z];
      // A schematic road in perspective, with moving vehicles and lane guides.
      ctx.fillStyle='#1d192a';ctx.beginPath();ctx.moveTo(...project(-1,0));ctx.lineTo(...project(1,0));ctx.lineTo(...project(1,1));ctx.lineTo(...project(-1,1));ctx.closePath();ctx.fill();
      for(const lane of [-1,-.35,.35,1]) {
        const p0=project(lane,0),p1=project(lane,1);
        ctx.setLineDash(lane===-1||lane===1?[]:[10,15]);line(...p0,...p1,lane===-1||lane===1?'#9771ac':'#675471',1.5);ctx.setLineDash([]);
      }
      for(let i=0;i<13;i++) {
        const z=((i/13+state.time*.08)%1),y=project(0,z)[1];
        line(cx-width*.7,y,cx+width*.7,y,'#9570ad12');
      }
      if(state.scene==='urban') {
        for(let i=0;i<6;i++) for(const side of [-1,1]) {
          const z=.1+i*.14,[x,y]=project(side*1.6,z),sz=12+z*20, bh=25+(i%3)*22;
          rect(x-sz/2,y-bh,sz,bh,'#2d233a');ctx.strokeStyle='#695076';ctx.strokeRect(x-sz/2,y-bh,sz,bh);
          for(let j=0;j<3;j++)line(x-sz/2+4,y-bh+9+j*12,x+sz/2-4,y-bh+9+j*12,'#a57bbe55');
        }
      } else {
        for(let i=0;i<8;i++) for(const side of [-1,1]) {
          const z=((i/8+state.time*.07)%1),[x,y]=project(side*1.2,z),sz=5+z*15;
          line(x,y,x,y-sz*2,'#89719b',2);line(x,y-sz*2,x-side*sz,y-sz*2,'#89719b',2);
          circle(x-side*sz,y-sz*2,2+z*2,'#d1b6e5');
        }
      }
      function car(lane,z,col,ego=false) {
        const [x,y]=project(lane,z),w=10+z*28,h=w*1.7;
        ctx.shadowBlur=ego?14:0;ctx.shadowColor='#b67bdd';
        rect(x-w/2,y-h,w,h,col);ctx.shadowBlur=0;
        rect(x-w*.36,y-h*.8,w*.72,h*.3,'#241d33');
        rect(x-w*.36,y-h*.25,w*.72,h*.12,'#32263f');
        rect(x-w*.4,y-h*.06,w*.23,3,ego?'#ede0fc':'#a75d94');
        rect(x+w*.18,y-h*.06,w*.23,3,ego?'#ede0fc':'#a75d94');
        if(ego){ctx.setLineDash([5,5]);ctx.strokeStyle='#b980e2';ctx.strokeRect(x-w*.85,y-h*1.3,w*1.7,h*1.6);ctx.setLineDash([]);}
      }
      for(let i=0;i<4;i++){const z=.15+((i*.22+state.time*.035)% .7);car(i%2===0?-.66:.67,z,i%2===0?'#7e6a8a':'#aaa0b4');}
      car(0,.83,'#c29ae3',true);
      const trail=ctx.createLinearGradient(0,height*.35,0,height*.9);trail.addColorStop(0,'#bd85ec00');trail.addColorStop(1,'#bd85ec33');
      ctx.fillStyle=trail;ctx.beginPath();ctx.moveTo(...project(-.12,.2));ctx.lineTo(...project(.12,.2));ctx.lineTo(...project(.12,.78));ctx.lineTo(...project(-.12,.78));ctx.closePath();ctx.fill();
      if(state.scene==='rain')for(let i=0;i<65;i++){const x=(i*71)%width,y=(i*37+state.time*120)%height;line(x,y,x-4,y+15,'#a496c744');}
      text(state.scene==='urban'?'URBAN SCENE':state.scene==='rain'?'RAIN SCENE':'HIGHWAY SCENE',20,height-22);
      text('示意车辆 · 路径与场景',width-165,height-22,'#7e6c90',10);
    }
    function robotics() {
      const s=Math.min(width/620,height/430),ox=width*.43,oy=height*.8;
      const l1=125*s,l2=110*s;
      const targetX=ox+(-90+state.value*2.4)*s;
      const targetY=oy-(state.scene==='high' ? 190 : state.scene==='low'?70:120)*s + Math.sin(state.time*1.2)*18*s;
      const dx=targetX-ox,dy=targetY-oy;
      const c2=Math.max(-1,Math.min(1,(dx*dx+dy*dy-l1*l1-l2*l2)/(2*l1*l2)));
      const a2=-Math.acos(c2),a1=Math.atan2(dy,dx)-Math.atan2(l2*Math.sin(a2),l1+l2*Math.cos(a2));
      const jx=ox+l1*Math.cos(a1),jy=oy+l1*Math.sin(a1),ex=jx+l2*Math.cos(a1+a2),ey=jy+l2*Math.sin(a1+a2);
      // Reach envelope and simple two-link inverse kinematics.
      ctx.setLineDash([3,7]);ctx.strokeStyle='#a078c044';ctx.beginPath();ctx.arc(ox,oy,l1+l2,Math.PI,0);ctx.stroke();ctx.setLineDash([]);
      line(35,oy+13,width-30,oy+13,'#695274',2);
      for(let x=50;x<width-30;x+=26)line(x,oy+14,x-12,oy+28,'#493554');
      line(ox,oy,jx,jy,'#4b355c',30*s);line(ox,oy,jx,jy,'#b29ac4',20*s);
      line(jx,jy,ex,ey,'#4b355c',24*s);line(jx,jy,ex,ey,'#dbcede',15*s);
      circle(ox,oy,19*s,'#d4bfdf');circle(ox,oy,10*s,'#78538d');circle(jx,jy,16*s,'#e1d2ea');circle(jx,jy,8*s,'#7d4f93');circle(ex,ey,9*s,'#be9ed1');
      rect(ox-32*s,oy,64*s,13*s,'#78618b');
      line(ex,ey,ex+10*s,ey+10*s,'#d7c1e7',5*s);line(ex+10*s,ey+10*s,ex+20*s,ey+5*s,'#d7c1e7',4*s);
      line(ex,ey,ex-8*s,ey+10*s,'#d7c1e7',5*s);line(ex-8*s,ey+10*s,ex-16*s,ey+5*s,'#d7c1e7',4*s);
      circle(targetX,targetY,22*s,'#ad66d81c');ctx.strokeStyle='#c38aed';ctx.strokeRect(targetX-9*s,targetY-9*s,18*s,18*s);
      line(targetX-28*s,targetY,targetX+28*s,targetY,'#ad66d866');line(targetX,targetY-28*s,targetX,targetY+28*s,'#ad66d866');
      text('TARGET / 目标位置',Math.min(targetX+28,width-150),targetY-18,'#c5a5d9');
      text('TWO-LINK ARM · 二维运动学示意',20,height-22);
    }
    function data() {
      const colors=['#c192e7','#9fbab8','#dfaf8f'];
      const centerX=width*.5,centerY=height*.58,rotation=state.time*.09;
      const scale=Math.min(width/650,height/450);
      const project=(x,y,z)=>{const a=x*Math.cos(rotation)-z*Math.sin(rotation),b=x*Math.sin(rotation)+z*Math.cos(rotation);return[centerX+a*scale,centerY+(b*.4-y)*scale];};
      for(let i=-4;i<=4;i++){line(...project(i*55,0,-230),...project(i*55,0,230),'#86669e33');line(...project(-230,0,i*55),...project(230,0,i*55),'#86669e33');}
      const num=150+Math.floor(state.value*5);
      for(let i=0;i<num;i++) {
        const category=i%3;
        if(state.scene==='vehicles'&&category!==0)continue;
        if(state.scene==='environment'&&category===0)continue;
        let x,y,z;
        if(category===0){x=-80+Math.sin(i*17.3)*65;y=15+((i*29)%50);z=-15+Math.cos(i*8.7)*32;}
        else if(category===1){x=105+Math.sin(i*7.3)*35;y=20+(i*37)%140;z=20+Math.cos(i*4.1)*45;}
        else{x=-220+(i*43)%440;y=1+(i%5);z=-200+(i*67)%400;}
        const [px,py]=project(x,y,z);circle(px,py,1.5+category*.2,colors[category]);
      }
      for(let i=0;i<3;i++){circle(25+i*100,height-25,3,colors[i]);text(['车辆示意','环境示意','地面示意'][i],35+i*100,height-21,'#bba5c8',10);}
      text('SYNTHETIC POINT CLOUD',20,75,'#9980ae',10);
    }
    function draw(){background();if(state.mode==='driving')driving();else if(state.mode==='robotics')robotics();else data();}
    function frame(now){const delta=Math.min((now-last)/1000,.05);last=now;if(!state.paused&&state.visible&&!document.hidden){state.time+=delta*(state.mode==='driving' ? .2+state.value/50 : 1);draw();}requestAnimationFrame(frame);}
    const ro=new ResizeObserver(resize);ro.observe(canvas);
    new IntersectionObserver(entries=>{state.visible=entries[0].isIntersecting;},{rootMargin:'100px'}).observe(canvas);
    requestAnimationFrame(frame);
    return { state, draw };
  }
  createScene($('#home-demo'));
  const demo=createScene($('#interactive-demo'),true);
  if(!demo)return;
  const modes = {
    driving:{title:'智能驾驶场景',en:'DRIVING SIMULATION',desc:'观察车辆沿道路行驶，切换道路场景，体验仿真场景的组织方式。',label:'场景类型',range:'动画速度',options:[['urban','城市道路'],['highway','高速道路'],['rain','雨天道路']]},
    robotics:{title:'机器人目标追踪',en:'ROBOTICS SIMULATION',desc:'用滑块移动目标，观察二维机械臂关节姿态的变化。此演示使用简化运动学计算。',label:'目标区域',range:'目标水平位置',options:[['mid','中位目标'],['high','高位目标'],['low','低位目标']]},
    data:{title:'训练数据可视化',en:'TRAINING DATA',desc:'旋转查看程序生成的点云，筛选类别并调整点的数量，体验数据检查的不同视角。',label:'显示类别',range:'点云密度',options:[['all','全部类别'],['vehicles','车辆示意'],['environment','环境与地面']]}
  };
  const select=$('#scene-select'),range=$('#demo-range'),pause=$('#pause-demo');
  const setPause=()=>{pause.textContent=demo.state.paused?'继续动画':'暂停动画';pause.setAttribute('aria-pressed',String(demo.state.paused));};setPause();
  const buttons=[...document.querySelectorAll('[data-demo]')];
  function choose(button){
    const mode=button.dataset.demo,m=modes[mode];
    buttons.forEach(b=>{b.setAttribute('aria-selected',String(b===button));b.tabIndex=b===button?0:-1;});
    const robotFilm = $('#robot-demo-film');
    robotFilm.hidden = mode !== 'robotics';
    const drivingFilm = $('#driving-demo-film');
    drivingFilm.hidden = mode !== 'driving';
    if (drivingFilm.hidden) drivingFilm.querySelector('video').pause();
    $('#demo-panel').hidden = !robotFilm.hidden || !drivingFilm.hidden;
    $('#interactive-demo-note').hidden = $('#demo-panel').hidden;
    if (robotFilm.hidden) robotFilm.querySelector('video').pause();
    if (!robotFilm.hidden || !drivingFilm.hidden) return;
    demo.state.mode=mode;demo.state.scene=m.options[0][0];demo.state.value=50;demo.state.time=0;
    $('#demo-title').textContent=m.title;$('#demo-desc').textContent=m.desc;$('#demo-en').textContent=m.en;
    $('#interactive-demo').setAttribute('aria-label',m.title+'交互概念演示');
    $('#scene-label').textContent=m.label;
    $('#range-label').replaceChildren(document.createTextNode(m.range+' '),Object.assign(document.createElement('output'),{id:'range-value',textContent:'50%'}));
    select.replaceChildren(...m.options.map(([value,text])=>new Option(text,value)));range.value=50;demo.draw();
  }
  buttons.forEach((b,i)=>{
    b.addEventListener('click',()=>choose(b));
    b.addEventListener('keydown',e=>{let n;if(e.key==='ArrowRight')n=(i+1)%buttons.length;else if(e.key==='ArrowLeft')n=(i+buttons.length-1)%buttons.length;else if(e.key==='Home')n=0;else if(e.key==='End')n=buttons.length-1;if(n!==undefined){e.preventDefault();buttons[n].focus();choose(buttons[n]);}});
  });
  select.addEventListener('change',()=>{demo.state.scene=select.value;demo.draw();});
  range.addEventListener('input',()=>{demo.state.value=+range.value;$('#range-value').textContent=range.value+'%';demo.draw();});
  pause.addEventListener('click',()=>{demo.state.paused=!demo.state.paused;setPause();});
})();
