// Ніч над Ірпенем. Справжнє місто (контури © OpenStreetMap), намальоване у браузері без бібліотек: WebGL2, HDR, сяйво ліхтарів, туман, відблиски у воді.
// Камеру веде прокрутка: розділ сторінки з data-shot - це кадр. Немає WebGL2 чи людина просить менше руху - лишаються готові знімки тих самих кадрів.
import { heron, VS as BVS, FRAG as BFS } from './heron.js?v=1';
const E = [-4600, -4500, 4200, 4900], HOST = '/irpin/city/', VER = 1;

// ── трохи математики (стовпчикові матриці, z угору) ──
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const norm = (a) => { const l = Math.hypot(...a) || 1; return a.map((v) => v / l); }, mix = (a, b, t) => a + (b - a) * t, clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), ease = (t) => t * t * t * (t * (t * 6 - 15) + 10);
const mul = (a, b) => { const o = new Float32Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3]; return o; };

// ── шейдери ──
const SKY = `
uniform vec3 uZen,uHor,uGlow,uSun,uSunC,uDisc; uniform float uStars,uCloud,uTime,uSunE,uHz;
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*vn(p);p=p*2.03+17.1;a*=.5;}return s;}
float GK=-1.;
vec3 sky(vec3 d,float full){
  float h=max(d.z,0.);vec3 c=mix(uHor,uZen,1.-exp(-h*4.6));
  float g=max(dot(normalize(d.xy+1e-5),normalize(uSun.xy)),0.);
  c+=uGlow*(pow(g,6.)*exp(-h*13.)*.9+pow(g,1.8)*exp(-h*6.5)*.26)*(full>.5?1.:max(GK,uHz));
  if(full>.5&&uDisc.r>.01){float k=max(dot(d,normalize(vec3(uSun.xy,uSunE))),0.);float w=min(uDisc.r/5.,1.);c+=uDisc*w*(smoothstep(.99984,.99992,k)*9.*smoothstep(-.004,.006,d.z)+pow(k,900.)*.5+pow(k,60.)*.05);}
  if(full>.5&&d.z>0.){
    vec2 q=d.xy/(d.z+.16);float n=fbm(q*vec2(1.1,1.9)+uTime*.004),m=fbm(q*3.1+9.-uTime*.006);
    float k=smoothstep(.46,.78,n*.72+m*.34)*uCloud*smoothstep(.0,.16,h);
    c=mix(c,c*.42+uGlow*.16*(.3+g)*exp(-h*3.)+uHor*.16,k);
    vec2 s=d.xy/(d.z+.35)*140.;vec2 i=floor(s);float r=h21(i);vec2 f=fract(s)-.5-(vec2(h21(i+3.),h21(i+7.))-.5)*.6;
    c+=vec3(.8,.9,1.)*uStars*step(.965,r)*smoothstep(.16,.0,length(f))*(.25+pow(h21(i+11.),4.)*2.2)*smoothstep(.05,.4,h)*(1.-k);
  }
  return c;}`;
const COMMON = `#version 300 es
precision highp float;precision highp int;precision highp sampler2D;
uniform mat4 uVP;uniform vec3 uEye;uniform float uFog,uPower,uMap,uLate,uMist,uLamp,uWet,uCut;uniform vec4 uExt;uniform sampler2D uTex;
const vec3 AMB=vec3(1.,.52,.2),WRM=vec3(1.,.7,.42);
`;
const LIGHT = SKY + `
float on(vec2 p){float q=vn(p/520.+3.)*.62+vn(p/170.)*.38;q=clamp((q-.2)/.6,0.,1.);return smoothstep(q-.02,q+.02,uPower*1.08-.04);}
vec4 lm(vec2 p){return texture(uTex,(p-uExt.xy)/(uExt.zw-uExt.xy));}
vec3 lampAt(vec2 p){vec4 t=lm(p);float o=on(p);return (AMB*t.r*t.r*2.2+WRM*t.g*t.g*2.2)*o*uLamp;}
uniform highp sampler2DShadow uShadow;uniform mat4 uSM;
vec3 sunAt(vec3 p,vec3 n){if(uSunC.r<.004)return vec3(0.);float l=max(dot(n,normalize(vec3(uSun.xy,uSunE))),0.);vec3 q=(uSM*vec4(p+n*.5,1.)).xyz*.5+.5;float v=1.;
  if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.&&q.z<1.){vec2 e=1.1/vec2(textureSize(uShadow,0));v=0.;for(int i=0;i<4;i++)v+=texture(uShadow,vec3(q.xy+(vec2(i&1,i>>1)*2.-1.)*e*.6,q.z-.0012));v*=.25;}
  return uSunC*l*v;}
uniform vec4 uHd[4];
vec3 heads(vec2 p){float s=0.;for(int i=0;i<4;i++){vec2 v=p-uHd[i].xy;float a=dot(v,uHd[i].zw),b=dot(v,vec2(-uHd[i].w,uHd[i].z)),k=2.+max(a,0.)*.10;s+=exp(-max(a,0.)/110.)*exp(-min(b*b/(k*k),60.))*smoothstep(0.,9.,a);}return vec3(1.,.92,.76)*s*1.9*(1.-uMap);}
vec3 haze(vec3 c,vec3 p){vec3 v=p-uEye;float d=length(v);vec3 dir=v/d;
  float a=uEye.z,b=p.z,H=90.;float dz=b-a;float av=abs(dz)<1.?exp(-a/H):H*(exp(-a/H)-exp(-b/H))/dz;
  float f=1.-exp(-d*uFog*(.35+1.5*max(av,0.)));
  {float m=H*.0+13.;float q=abs(dz)<1.?exp(-a/m):m*(exp(-a/m)-exp(-max(b,0.)/m))/dz;f=1.-(1.-f)*exp(-d*uMist*max(q,0.)*(.35+1.3*vn(p.xy/260.+uTime*.01)));}
  f=max(f,smoothstep(3500.,14000.,d));
  GK=smoothstep(1800.,9000.,d);vec3 hc=sky(normalize(vec3(dir.xy,max(dir.z,.002))),0.);GK=-1.;return mix(c,hc,clamp(f,0.,1.));}
`;
const HEAD = COMMON + '#define SUN\n' + LIGHT;
const S = {
  sky: [`#version 300 es
out vec2 p;void main(){p=vec2((gl_VertexID<<1)&2,gl_VertexID&2)*2.-1.;gl_Position=vec4(p,1.,1.);}`,
  `#version 300 es
precision highp float;in vec2 p;out vec4 o;uniform mat4 uInv;uniform vec3 uEye;uniform float uFlip;${SKY}
void main(){vec4 q=uInv*vec4(p,1.,1.);vec3 d=normalize(q.xyz/q.w-uEye);d.z*=uFlip;o=vec4(sky(d,1.),1.);}`],
  ground: [COMMON + `out vec3 w;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2)*2.-1.;w=vec3(p*42000.,0.);gl_Position=uVP*vec4(w,1.);}`,
  HEAD + `in vec3 w;out vec4 o;uniform vec3 uUp,uMoon;
void main(){vec4 t=lm(w.xy);float d=length(w-uEye);float n=vn(w.xy*.16)*.5+vn(w.xy*.043)*.7,m=fbm(w.xy*.004);
  float inb=step(uExt.x,w.x)*step(w.x,uExt.z)*step(uExt.y,w.y)*step(w.y,uExt.w);float wood=mix(smoothstep(.42,.62,m),t.a,inb);t.rgb*=inb;
  vec3 al=mix(mix(vec3(.085,.09,.052),vec3(.12,.105,.075),m),vec3(.04,.045,.028),wood)*(.55+.75*n);
  float ao=1.-.72*t.b;vec3 c=al*(uUp*ao+uMoon*.45*ao+sunAt(w,vec3(0,0,1))*vec3(1.25,1.45,1.35)+heads(w.xy)*.45+(AMB*t.r*t.r*2.2+WRM*t.g*t.g*2.2)*on(w.xy)*uLamp*mix(1.,.5,wood));
  c=mix(c,vec3(.0075,.0095,.0125)*(1.-.75*t.b)+vec3(.001,.004,.002)*wood,uMap);o=vec4(haze(c,w),1.);}`],
  flat: [COMMON + `layout(location=0) in vec2 a;layout(location=1) in vec3 b;out vec3 w;out vec3 k;void main(){w=vec3(a,0.);k=b;gl_Position=uVP*vec4(w,1.);}`,
  HEAD + `in vec3 w,k;out vec4 o;uniform vec3 uUp,uMoon,uCol;uniform float uDraw,uMirror;uniform vec2 uRes;uniform sampler2D uRefl;
vec3 wet(vec3 c,float amt){if(uWet<.01||uMirror<.5)return c;vec3 dir=normalize(w-uEye);float d=length(w-uEye),pud=smoothstep(.44,.62,vn(w.xy*.21)*.62+vn(w.xy*.83)*.38)*amt;vec2 q=gl_FragCoord.xy/uRes;
  vec2 n=(vec2(vn(w.xy*6.),vn(w.xy*6.+31.))-.5)*(1.-.8*pud);float fr=.05+.95*pow(1.-max(-dir.z,0.),4.),sp=mix(.10,.012,pud);vec3 m=vec3(0.);float tw=0.;
  for(int i=0;i<9;i++){float f=(float(i)-4.)/4.,g=exp(-f*f*2.2);m+=texture(uRefl,q+vec2(n.x*.014,f*sp+n.y*.03)).rgb*g;tw+=g;}
  return mix(c,c*(1.-.45*uWet)+m/tw*fr*mix(.42,1.,pud)*amt,uWet);}
void main(){float cls=floor(k.x+.5),v=abs(k.y);vec3 c;float a=1.;
  if(cls>9.5){float r=k.z*uDraw;if(k.z>uDraw)discard;float e=1.-smoothstep(.55,1.,v);float tip=exp(-(uDraw-k.z)/90.);float x=abs(k.y)*7.,far=smoothstep(60.,500.,length(w-uEye));float core=1.-smoothstep(mix(.05,1.6,far),mix(.13,3.4,far),x);e=core*1.6+.10*exp(-x*.9)*(1.-v);o=vec4(uCol*(1.+4.*tip)*(core*1.1+.45),clamp(e,0.,1.));return;}
  if(cls>8.5){ // вода: небо, туман і витягнуті відблиски ліхтарів з того берега
    vec3 dir=normalize(w-uEye);float d=length(w-uEye),q=1./(1.+d*.004);vec2 n=vec2(vn(w.xy*.33+uTime*.35)-.5,vn(w.xy*.31+40.-uTime*.3)-.5)*.10*q+vec2(vn(w.xy*1.3-uTime*.7)-.5,vn(w.xy*1.2+uTime*.6)-.5)*.05*q;
    vec3 r=reflect(dir,normalize(vec3(n,1.)));r.z=abs(r.z);float fr=.03+.97*pow(1.-max(-dir.z,0.),5.);c=sky(r,1.)*mix(.22,1.,fr);
    vec2 hd=normalize(r.xy);vec3 s=vec3(0.);float st=8./max(r.z,.08);for(int i=1;i<7;i++){float f=float(i);s+=lampAt(w.xy+hd*min(st*(.35+f*.55),240.))*(1.15-f*.13);}
    c+=s*(.10+.55*fr);
    if(uMirror>.5){vec2 q2=gl_FragCoord.xy/uRes;float k=clamp(90./d,.12,1.);vec3 m=vec3(0.);for(int i=0;i<6;i++){float f=(float(i)-2.)/6.;m+=texture(uRefl,q2+vec2(n.x*.10,n.y*.55+f*.022)*k).rgb;}m/=6.;c=mix(vec3(.004,.007,.010),m,.12+.88*pow(1.-max(-dir.z,0.),3.));}
    c=mix(c,vec3(.012,.026,.040),uMap);}
  else if(cls>6.5){ // перон
    float n=vn(w.xy*.7);vec3 al=vec3(.20,.195,.18)*(.75+.4*n);al=mix(al,vec3(.6,.42,.05),smoothstep(.03,.0,abs(v-.86)-.03));c=al*(uUp+uMoon*.5+lampAt(w.xy)*1.3+heads(w.xy)*.4);c*=.82+.18*smoothstep(.02,.05,abs(fract(k.z/2.)-.5)*2.)*smoothstep(.02,.05,abs(fract(k.y*1.6)-.5)*2.);c=wet(c,1.);c=mix(c,vec3(.09,.095,.105),uMap);}
  else if(cls>5.5){ // колія
    float x=k.y*3.75;float rail=smoothstep(.16,.05,abs(abs(x)-.76)),sl=step(.5,fract(k.z/.62))*step(abs(x),1.35);float fw=fwidth(k.z)/.62;sl=mix(sl,.5*step(abs(x),1.35),clamp(fw,0.,1.));
    vec3 al=mix(vec3(.075,.068,.06),vec3(.11,.1,.09),sl);vec3 L=uUp+uMoon*.5+lampAt(w.xy)+sunAt(w,vec3(0,0,1))*2.+heads(w.xy);c=al*L;c+=rail*heads(w.xy)*.9;vec3 dir=normalize(w-uEye);vec3 r=reflect(dir,vec3(0,0,1));c+=rail*(sky(r,0.)*.55+lampAt(w.xy)*.16+.02*uUp);a=1.-smoothstep(.85,1.,v);c=mix(c,vec3(.07,.075,.085),uMap);a=mix(a,step(v,.55),uMap);}
  else{ // асфальт
    float n=vn(w.xy*.9)*.5+vn(w.xy*.11)*.5;vec3 al=mix(vec3(.105,.1,.095),vec3(.15,.13,.1),step(4.5,cls))*(.7+.5*n);vec3 L=lampAt(w.xy);
    float dash=cls<2.5?(1.-smoothstep(.012,.03,v))*step(.45,fract(k.z/9.)):0.;float fw=fwidth(k.z)/9.;dash*=1.-clamp(fw*2.,0.,1.);al=mix(al,vec3(.5),dash*.7);
    c=al*(uUp+uMoon*.5+L*1.25+sunAt(w,vec3(0,0,1))*2.);vec3 dir=normalize(w-uEye);float fr=pow(1.-max(-dir.z,0.),5.);if(cls<4.5)c+=fr*(sky(reflect(dir,vec3(0,0,1)),0.)*.05+L*.05);if(cls<4.5)c=wet(c,1.);a=1.-smoothstep(.86,1.,v);if(cls>4.5)a*=.6;
    c=mix(c,cls<.5?vec3(.115,.135,.155):cls<2.5?vec3(.062,.074,.088):vec3(.026,.032,.040),uMap);if(cls>3.5)a*=1.-.7*uMap;}
  o=vec4(haze(c,w),a);}`],
  house: [COMMON + `layout(location=0) in vec3 a;layout(location=1) in float au;layout(location=2) in float id;layout(location=3) in vec3 n;layout(location=4) in vec3 k;
out vec3 w,N;out vec2 uv;flat out float bid,kind,top,tone;flat out vec2 at;
void main(){w=a*.25;w.z=min(w.z,uCut);uv=vec2(au*.0625,w.z);N=n;bid=id;kind=k.x;top=k.y*.25;tone=k.z/255.;at=w.xy;gl_Position=uVP*vec4(w,1.);}`,
  HEAD + `in vec3 w,N;in vec2 uv;flat in float bid,kind,top,tone;flat in vec2 at;out vec4 o;uniform vec3 uUp,uMoon,uMoonD;uniform float uLit,uHall,uHallOn;
float hs(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}
vec3 warm(float r){vec3 a=vec3(1.,.36,.09),b=vec3(1.,.52,.19),c=vec3(1.,.70,.40),d=vec3(.72,.84,1.);return r<.5?mix(a,b,r*2.):r<.88?mix(b,c,(r-.5)/.38):mix(c,d,(r-.88)/.12);}
vec3 room(vec3 d,vec3 n,vec2 f,float a,float b){                 // кімната за вікном: промінь у коробці 3.1 x 3 x 4
  vec3 v=vec3(dot(d,vec3(-n.y,n.x,0.)),d.z,max(-dot(d,n),.03)),q=vec3(f*vec2(3.1,3.),0.);vec3 t=vec3(((v.x>0.?3.1:0.)-q.x)/(abs(v.x)<1e-4?1e-4:v.x),((v.y>0.?3.:0.)-q.y)/(abs(v.y)<1e-4?1e-4:v.y),4./v.z);float m=min(t.x,min(t.y,t.z));vec3 h=q+v*m,l=h-vec3(1.2+a*.7,2.6,1.9);
  float I=1.5/(1.+dot(l,l)*.55);vec3 al=t.z<=m?mix(vec3(.85,.74,.60),vec3(.62,.70,.66),step(.6,b)):t.x<=m?vec3(.72,.62,.50):v.y>0.?vec3(1.):vec3(.32,.20,.12);
  if(t.z<=m){float s=step(abs(h.x-(.7+b*1.6)),.55)*step(h.y,1.9)*step(.3,a);al=mix(al,vec3(.20,.13,.09),s);}
  return al*(I+.10)+vec3(1.,.9,.75)*2.2*exp(-dot(l,l)*22.);}
vec3 floors(float h){float f=clamp(floor(h/3.+.3),1.,17.);return mix(vec3(.060,.056,.054),vec3(.86,.60,.33),pow((f-1.)/11.,.85));}
void main(){vec3 n=normalize(N);float isHall=step(abs(bid-uHall),.5);vec3 L=uUp*(.55+.45*n.z)+uMoon*max(dot(n,uMoonD),0.)+sunAt(w,n);vec3 c;
  if(kind>1.5){ // дах
    vec3 al=kind>2.5?vec3(.13,.13,.128):mix(mix(vec3(.17,.085,.055),vec3(.085,.10,.088),step(.45,tone)),vec3(.12,.115,.11),step(.72,tone));al*=.6+.6*fract(tone*7.3);
    float r=vn(w.xy*.8);al*=.75+.5*r;c=al*(L+lampAt(w.xy)*.05);
    c=mix(c,floors(top)*(.75+.25*n.z)*(.35+.65*max(dot(n,normalize(vec3(-.4,-.5,.8))),0.)),uMap);
  }else{
    vec3 al=mix(mix(vec3(.46,.43,.37),vec3(.52,.44,.32),step(.35,tone)),mix(vec3(.38,.30,.24),vec3(.42,.44,.41),step(.85,tone)),step(.62,tone))*(.6+.45*fract(tone*5.1));
    float tall=kind;vec2 cell=vec2(uv.x/3.1,uv.y/3.);vec2 fw=fwidth(cell);float mf=max(fw.x,fw.y),lod=smoothstep(.45,1.,mf);
    vec2 id=floor(cell),f=fract(cell);vec2 aa=max(fw,vec2(.02));float wx=smoothstep(.24-aa.x,.24+aa.x,f.x)*(1.-smoothstep(.76-aa.x,.76+aa.x,f.x)),wy=smoothstep(.27-aa.y,.27+aa.y,f.y)*(1.-smoothstep(.80-aa.y,.80+aa.y,f.y));float win=wx*wy*step(uv.y,top-.6);
    float r1=hs(vec3(id,bid)),r2=hs(vec3(id,bid+37.)),r3=hs(vec3(id,bid+91.));float bh=hs(vec3(bid,bid*.37,3.));float share=mix(uLit*(tall>.5?.75+.5*bh:step(.25,bh)*(.35+.9*bh)),.8,isHall*uHallOn);
    float pw=max(on(at),isHall*uHallOn),lit=step(r1,share)*pw,late=step(r1,.02+.02*step(bid,9000.))*uLate;lit=max(lit,late*.8);
    vec3 e_=vec3(1.);// у вікні: штора збоку, світліше зверху
    float cur=mix(1.,.45,step(.5,r3)*smoothstep(.02,.0,abs(f.x-(.24+.18*r2))-.09));float inner=(.55+.7*smoothstep(.25,.8,f.y))*cur*(1.-.75*smoothstep(.02,.0,abs(f.x-.5)-.008)*(1.-lod));
    float close=1.-smoothstep(.02,.10,mf);if(close>.01&&lit>.05){vec3 rm=room(normalize(w-uEye),n,f,r2,r3);float shr=mix(1.,.55,step(.42,r3));inner=mix(inner,1.,close*step(r3,.42));rm=mix(vec3(dot(rm,vec3(.33)))*.5+.35,rm,step(r3,.42));e_=mix(vec3(1.),rm*1.5,close)*mix(1.,shr,close);}
    vec3 e=warm(r2)*(.16+1.5*r3*r3*r3)*lit*win*inner*e_;
    float lx=smoothstep(.45,1.,fw.x),ly=smoothstep(.45,1.,fw.y),r4=hs(vec3(floor(cell.x/5.),id.y,bid+13.));
    vec3 avg=warm(.2+.4*r4)*(share*pw+.025*uLate)*step(uv.y,top-.6)*mix(wy*.20*(.25+1.5*r4),.075,ly)*mix(1.,.8,lx);
    vec3 em=mix(e,avg,lod)*3.1;
    {float nr=1.-smoothstep(.03,.14,mf);float seam=max(1.-smoothstep(.006,.016,abs(f.y-.02)),(1.-smoothstep(.006,.014,abs(fract(cell.x*.5)-.5)*2.))*.8)*tall;float fr=smoothstep(.20,.235,f.x)*(1.-smoothstep(.765,.80,f.x))*smoothstep(.23,.265,f.y)*(1.-smoothstep(.805,.84,f.y))-win;al*=1.-.42*seam*nr;al=mix(al,vec3(.62,.62,.60),clamp(fr,0.,1.)*nr*.7);
      float bal=step(.62,hs(vec3(id.x,bid,5.)))*tall*step(1.,id.y);float slab=bal*step(.06,f.x)*step(f.x,.94)*step(f.y,.30);al=mix(al,al*1.25*(.9+.1*sin(uv.x*22.)),slab*nr);al*=1.-.5*bal*nr*(1.-smoothstep(.0,.05,abs(f.y-.305)));al*=.86+.22*vn(vec2(uv.x*.35,uv.y*.9+bid));}
    al=mix(al,vec3(.02,.025,.03),win*(1.-lod)*.92+lod*.22);
    vec3 g=lampAt(w.xy+n.xy*7.)*(exp(-max(w.z-3.,0.)/7.)*.8+.05);float ao=mix(.35,1.,smoothstep(0.,9.,w.z));
    vec3 rf=win*(1.-lod)*(1.-lit)*sky(vec3(reflect(normalize(w-uEye),n).xy,.25),0.)*.35;
    c=al*(L*ao+g)+em+rf+al*isHall*uHallOn*vec3(1.,.62,.3)*.5*exp(-w.z/4.);
    c=mix(c,floors(top)*(.18+.34*max(dot(n,normalize(vec3(-.6,-.5,.2))),0.))*(.72+.28*smoothstep(.0,.10,abs(fract(w.z/3.)-.0))),uMap);c+=vec3(1.,.62,.26)*uMap*1.6*step(uCut+.5,top)*smoothstep(uCut-3.2,uCut,w.z);
  }
  o=vec4(haze(c,w),1.);}`],
  tree: [COMMON + `layout(location=0) in vec4 a;uniform vec3 uRight;out vec3 w;out vec2 uv;out float r,hy,kd;
void main(){float k=floor(a.w);r=fract(a.w);vec2 q=vec2(gl_VertexID&1,gl_VertexID>>1);vec3 v=normalize(uEye-vec3(a.xy,0.));vec3 up=normalize(vec3(-v.xy*v.z*.75,1.-v.z*v.z*.75));float s=a.z*(1.-uMap);
  float g=step(3.5,k);w=vec3(a.xy,-.2)+uRight*(q.x-.5)*s*mix(.52,2.08,g)*(r>.5?1.:-1.)*(k>6.5?.66+.62*fract(r*7.):1.)+up*q.y*s*1.04;hy=q.y;kd=k;uv=g>.5?vec2((mod(k,2.)+mix(.008,.992,q.x))/2.,k>5.5?mix(.997,.755,q.y):mix(.747,.504,q.y)):vec2((k+mix(.01,.99,q.x))/4.,mix(.497,.002,q.y));gl_Position=uVP*vec4(w,1.);}`,
  HEAD + `in vec3 w;in vec2 uv;in float r,hy,kd;out vec4 o;uniform sampler2D uTree;uniform vec3 uUp,uMoon;
void main(){vec4 t=texture(uTree,uv);float a=t.a;a=(a-.45)/max(fwidth(a),.0001)+.5;a=min(a,1.)*smoothstep(2.5,7.,length(w-uEye));if(a<.05)discard;vec3 al=pow(t.rgb,vec3(2.2))*mix(vec3(.20,.27,.15),vec3(.27,.25,.12),step(.8,r)*fract(r*9.));
  if(kd>5.5)al=pow(t.rgb,vec3(2.2))*(kd<6.5?vec3(.50,.36,.19):vec3(.30,.30,.15))*(.62+.65*fract(r*13.));vec3 lv=normalize(vec3(uEye.xy-w.xy,.01));float hgt=hy;vec3 c=al*(uUp*(.4+.9*hgt)+uMoon*.7*hgt+lampAt(w.xy)*exp(-max(w.z-5.,0.)/6.)*.75+uGlow*.10*hgt+sunAt(w,normalize(vec3(uSun.xy,.3)))*(.25+.45*hgt));o=vec4(haze(c,w),clamp(a,0.,1.));}`],
  dot: [COMMON + `layout(location=0) in vec4 a;layout(location=1) in vec4 b;uniform float uPx,uMin;uniform float uAll;out vec4 c;out float sz;${SKY}
float on(vec2 p){float q=vn(p/520.+3.)*.62+vn(p/170.)*.38;q=clamp((q-.2)/.6,0.,1.);return smoothstep(q-.02,q+.02,uPower*1.08-.04);}
void main(){gl_Position=uVP*vec4(a.xyz,1.);float d=max(gl_Position.w,1.);float s=a.w*uPx/d,m=max(s,uMin);float k=min(1.,s*s/(m*m));gl_PointSize=m;sz=m;
  float f=exp(-d*uFog*.55);c=vec4(b.rgb*b.a*k*f*mix(on(a.xy)*uLamp,1.,uAll),1.);}`,
  `#version 300 es
precision highp float;in vec4 c;in float sz;out vec4 o;void main(){vec2 q=gl_PointCoord*2.-1.;float r=dot(q,q);if(r>1.)discard;float e=1.-r,k=smoothstep(5.,18.,sz);float g=mix(exp(-r*5.)-.0067,exp(-r*110.)*2.2+pow(e,4.)*.022/(r*3.+.12),k);o=vec4(c.rgb*g,0.);}`],
  box: [COMMON + `uniform vec4 uCar;uniform vec3 uSize;out vec3 w,l,n;
void main(){int i=gl_VertexID;int f=i/6,k=i%6;vec2 q=vec2(k==1||k==2||k==4?1.:-1.,k==2||k==4||k==5?1.:-1.);vec3 p,m;float s=(f&1)==0?1.:-1.;if(f<2){p=vec3(q.x,s,q.y);m=vec3(0,s,0);}else if(f<4){p=vec3(s,q.x,q.y);m=vec3(s,0,0);}else{p=vec3(q,s);m=vec3(0,0,s);}
  l=p*uSize;n=m;vec2 d=uCar.zw;w=vec3(uCar.xy+d*l.x+vec2(-d.y,d.x)*l.y,l.z+uSize.z+.35);n=vec3(d*m.x+vec2(-d.y,d.x)*m.y,m.z);gl_Position=uVP*vec4(w,1.);}`,
  HEAD + `in vec3 w,l,n;out vec4 o;uniform vec3 uUp,uMoon,uSize;uniform vec4 uCar;uniform float uHead,uCarN,uBlur;
float bx(float x,float a,float b,float s){return clamp((min(x+s,b)-max(x-s,a))/(2.*s),0.,1.);}   // частка смуги [a,b] під розмитим штрихом
void main(){float z=l.z+uSize.z,X=l.x,side=step(uSize.y-.02,abs(l.y)),fw=max(fwidth(X)*.7,uBlur*.5+.02),fz=max(fwidth(z)*.7,.012);
  vec3 al=mix(vec3(.030,.085,.26),vec3(.72,.46,.045),smoothstep(1.55,1.60,z));al=mix(al,vec3(.030,.085,.26),smoothstep(2.92,2.97,z));al=mix(al,vec3(.028,.028,.030),1.-smoothstep(.62,.68,z));if(z>uSize.z*2.-.06||n.z>.5)al=vec3(.13,.14,.15);
  float u=mod(X+.9+40.,1.8)-.9,door=0.,win=0.,frame=0.,dw=0.;
  if(side>.5){for(int i=0;i<2;i++){float c=i==0?-5.4:5.4;door=max(door,bx(X,c-.68,c+.68,fw));dw=max(dw,max(bx(X,c-.55,c-.10,fw),bx(X,c+.10,c+.55,fw)));frame=max(frame,max(bx(X,c-.72,c-.66,fw),max(bx(X,c+.66,c+.72,fw),bx(X,c-.02,c+.02,fw))));}
    float ends=1.-smoothstep(8.6,8.9,abs(X));win=bx(u,-.62,.62,fw)*(1.-door)*ends*bx(z,1.86,2.76,fz);win=max(win,dw*bx(z,1.75,2.72,fz));al*=1.-.75*frame*bx(z,.8,2.9,fz);al=mix(al,vec3(.55,.56,.56),(bx(u,-.70,.70,fw)*(1.-door)*ends*bx(z,1.78,2.84,fz)-win)*.55*step(win,.5));al*=.88+.12*step(.03,abs(fract(z*5.)-.5));}
  vec3 dir=normalize(w-uEye),N=normalize(n),L=uUp*(.6+.5*N.z)+uMoon*.5+lampAt(w.xy+N.xy*2.)*(.35+.5*exp(-abs(w.z-3.)/3.))+sunAt(w,N);vec3 c=al*L*1.3;
  float fr=pow(1.-abs(dot(dir,N)),5.);c+=sky(vec3(reflect(dir,N).xy,.12),0.)*(.05+.6*fr)*side*.8;
  // салон: стеля зі світлом, сидіння, люди
  vec2 dc=uCar.zw;vec3 v=vec3(dot(dir.xy,dc),dir.z,abs(dot(dir.xy,vec2(-dc.y,dc.x))));float dp=1.05/max(v.z,.10),ix=X+v.x*dp,iz=z+v.y*dp;float sb=fw+.03;
  float seat=0.;{float q=mod(ix+.9+40.,1.8)-.9;seat=bx(q,-.42,.42,sb)*(1.-smoothstep(2.02,2.10,iz));float id=floor((ix+.9+40.)/1.8)+uCarN*31.;float who=step(.52,h21(vec2(id,3.)));float hx=q-(h21(vec2(id,7.))-.5)*.5;float head=1.-smoothstep(.10,.14+fw*.7,length(vec2(hx/(1.+fw*2.2),iz-2.28)));float bd=(1.-smoothstep(.20,.26+fw*.6,abs(hx)))*(1.-smoothstep(2.10,2.16,iz));seat=max(seat,who*max(head,bd));}
  vec3 inn=mix(vec3(1.,.80,.54),vec3(1.,.90,.72),step(.5,h21(vec2(uCarN,9.))))*(.55+.5*smoothstep(1.8,2.9,iz));inn+=vec3(1.,.93,.80)*2.0*bx(iz,2.86,3.02,.03+fz)*(.35+.65*bx(mod(ix+40.,3.6),.4,3.2,sb));inn*=1.-.86*seat;c=mix(c,inn*.52,win*.94);
  if(uHead>.5&&l.x>uSize.x-.02){float g=smoothstep(1.32,1.24,abs(l.y))*smoothstep(1.85,1.92,z)*(1.-smoothstep(2.8,2.87,z));c=al*L*1.2;c=mix(c,vec3(.10,.115,.13)+vec3(1.,.8,.5)*.10,g);c+=vec3(1.,.93,.78)*42.*smoothstep(.20,.09,length(vec2(abs(l.y)-1.02,z-1.12)));c+=vec3(1.,.95,.85)*20.*smoothstep(.16,.07,length(vec2(l.y,z-3.12)));c+=vec3(1.,.6,.2)*.9*step(abs(l.y),.5)*step(abs(z-2.66),.09);}
  o=vec4(haze(c,w),1.);}`],
};
const FS = `#version 300 es
precision highp float;uniform sampler2D t;uniform vec2 px;out vec4 o;`, QUAD = S.sky[0].replace('out vec2 p;', 'out vec2 p,uv;').replace('gl_Position', 'uv=p*.5+.5;gl_Position');
S.bird = [COMMON + BVS, HEAD + BFS];
S.shHouse = [S.house[0], `#version 300 es
precision lowp float;void main(){}`]; S.shTree = [S.tree[0], `#version 300 es
precision mediump float;in vec2 uv;uniform sampler2D uTree;void main(){if(texture(uTree,uv).a<.42)discard;}`];
S.beam = [COMMON + `layout(location=0) in vec2 a;uniform vec3 uRight;out vec2 q;out float d;void main(){q=vec2(gl_VertexID&1,gl_VertexID>>1);d=length(vec3(a,0.)-uEye);vec3 w=vec3(a,0.)+uRight*(q.x-.5)*max(16.,d*.010)+vec3(0,0,q.y*(210.+120.*fract(a.x*.37)));gl_Position=uVP*vec4(w,1.);}`, `#version 300 es
precision highp float;in vec2 q;in float d;out vec4 o;uniform float uK;void main(){float x=abs(q.x*2.-1.);float g=exp(-x*x*22.)*.9+exp(-x*x*5.)*.16;o=vec4(vec3(1.,.60,.22)*g*pow(max(1.-q.y,0.),1.9)*smoothstep(0.,.02,q.y)*uK,0.);}`];
S.cone = [COMMON + `layout(location=0) in vec4 a;uniform vec3 uRight;out vec2 q;out float k;void main(){q=vec2(gl_VertexID&1,gl_VertexID>>1);float d=length(vec3(a.xy,a.z)-uEye);k=smoothstep(520.,60.,d)*smoothstep(3.,14.,d)*(1.-uMap);float R=mix(6.5,9.5,a.w);vec3 w=vec3(a.xy,0.)+uRight*(q.x-.5)*2.*R+vec3(0,0,q.y*(a.z+.3));gl_Position=k>.002?uVP*vec4(w,1.):vec4(2.,2.,2.,1.);w=vec3(a.xy,0.);q.x=q.x*2.-1.;k*=1.;}`, `#version 300 es
precision highp float;in vec2 q;in float k;out vec4 o;uniform float uK;void main(){float h=1.-q.y,r=.05+h*.80,x=abs(q.x)/r;float g=exp(-x*x*2.6)*exp(-h*1.9)*smoothstep(0.,.22,q.y);o=vec4(vec3(1.,.60,.27)*g*k*uK,0.);}`];
S.post = [COMMON + `layout(location=0) in vec3 a;out vec3 w;void main(){w=a;gl_Position=uVP*vec4(a,1.);}`, HEAD + `in vec3 w;out vec4 o;uniform vec3 uUp;void main(){float d=length(w-uEye);o=vec4(vec3(.05)*uUp+lampAt(w.xy)*.02,(1.-smoothstep(120.,420.,d))*(1.-uMap));}`];
S.down = [QUAD, FS + `in vec2 uv;uniform float first;vec3 s(vec2 d){vec3 c=min(texture(t,uv+d*px).rgb,vec3(60.));return first>.5?c/(1.+max(c.r,max(c.g,c.b))*.10):c;}
void main(){vec3 a=s(vec2(0.))*.25+(s(vec2(1,1))+s(vec2(-1,1))+s(vec2(1,-1))+s(vec2(-1,-1)))*.125+(s(vec2(2,0))+s(vec2(-2,0))+s(vec2(0,2))+s(vec2(0,-2)))*.0625;o=vec4(a,1.);}`];
S.up = [QUAD, FS + `in vec2 uv;uniform float k;void main(){vec3 a=vec3(0.);for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){float w=(x==0?2.:1.)*(y==0?2.:1.)/16.;a+=texture(t,uv+vec2(x,y)*px*1.15).rgb*w;}o=vec4(a*k,1.);}`];
S.dof = [QUAD, FS + `in vec2 uv;uniform sampler2D t1,dep;uniform float foc,ap,maxr;
float lin(float z){return 120000./(60001.-(z*2.-1.)*59999.);}
float coc(float d){return clamp((1./foc-1./d)*ap,-1.,1.)*maxr;}
void main(){float cd=lin(texture(dep,uv).r),cs=abs(coc(cd)),tot=1.,near=0.,r=.9,st=maxr*maxr/92.;vec3 c=texture(t,uv).rgb;
  for(int i=0;i<46;i++){float a=float(i)*2.39996;if(r>maxr)break;vec2 q=uv+vec2(cos(a)*.74,sin(a))*r*px;float sd=lin(texture(dep,q).r),sc=coc(sd),ss=abs(sc);if(sd>cd)ss=min(ss,cs*2.);float m=smoothstep(r-.7,r+.7,ss);vec3 v=r>4.?texture(t1,q).rgb:texture(t,q).rgb;c+=mix(c/tot,v,m);tot+=1.;near+=step(sd,cd)*step(sc,0.)*m;r+=st/r;}
  o=vec4(c/tot,max(smoothstep(.55,1.8,cs),clamp(near/tot*2.6,0.,1.)));}`];
S.streak = [QUAD, FS + `in vec2 uv;uniform float first;void main(){vec3 c=vec3(0.);float w=0.;for(int i=-8;i<9;i++){float f=float(i)/8.,g=exp(-f*f*(first>.5?2.:3.2));vec3 s=texture(t,uv+vec2(float(i)*px.x,0.)).rgb;if(first>.5){float l=max(s.r,max(s.g,s.b));s*=smoothstep(4.2,8.5,l);}c+=s*g;w+=g;}o=vec4(c/w,1.);}`];
S.out = [QUAD, FS + `in vec2 uv,p;uniform sampler2D b;uniform float exposure,bloom,seed,shade;uniform vec2 res;uniform vec4 text;
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
uniform float blur,grain,dk,sk;uniform sampler2D dq,sq;void main(){vec3 bl=texture(b,uv).rgb;vec4 df=texture(dq,uv);vec3 c=mix(mix(texture(t,uv).rgb,df.rgb,df.a*dk)+bl*bloom,bl*.27,blur);c+=texture(sq,uv).rgb*vec3(.62,.80,1.15)*sk;c*=exposure;c*=1.-.30*dot(p*vec2(.8,.72),p*vec2(.8,.72));
  float q=1.-smoothstep(text.x,text.y,length(uv*text.zw));c*=mix(1.,shade,q)*(1.-.72*smoothstep(.80,1.,uv.y)*(1.-shade));
  c=aces(c);c=pow(c,vec3(1./2.2));c=mix(c,c*c*(3.-2.*c),.48);float l=dot(c,vec3(.3,.6,.1));c=mix(vec3(l),c,1.08);c+=(1.-smoothstep(0.,.42,l))*vec3(-.012,.002,.014)+smoothstep(.45,.95,l)*vec3(.012,.004,-.014);
  float g=fract(sin(dot(gl_FragCoord.xy+seed,vec2(12.9898,78.233)))*43758.5453)-.5;c+=g*.022*grain;o=vec4(c,1.);}`];

// ── кадри: звідки дивимось, куди, і яке світло. m - те саме для вузького екрана ──
const NIGHT = { zen: [.0016, .0032, .0062], hor: [.012, .020, .026], glow: [.030, .020, .010], sun: [-.7, .6], stars: 1, cloud: .7, up: [.012, .018, .026], moon: [.030, .044, .058], fog: .00016, ex: 1.25, lit: .34, power: 1, late: 1, map: 0, hall: 0, sh: 0, walk: 0, loop: 0, train: 1, mirror: 0, mist: .0009, lamp: 1, hz: .34, sune: .1, sunc: [0, 0, 0], disc: [0, 0, 0], shade: .20, blur: 0, lead: 0, wet: 0, cut: 200, cone: .5, foc: 60, ap: 0, bc: [6, 4, 46], br: 20, seen: 1 };
const SHOT = {   // e - куди камера доїжджає, поки сцена на екрані
  dusk: { shade: .45, mirror: 1, mist: .0015, lead: 1, at: [705, -2240, 5], to: [545, -1400, 9], fov: 30, sx: 0, sy: -.02, foc: 5.6, ap: 5, m: { fov: 44, sy: .13, foc: 6.6, ap: 3.4 }, zen: [.012, .034, .092], hor: [.070, .092, .170], glow: [1.45, .44, .105], disc: [5.5, 1.7, .42], sun: [-.80, .60], sune: .045, stars: .1, cloud: 1, up: [.036, .056, .105], moon: [.02, .014, .010], fog: .00006, ex: .92, lit: .32, cone: 0 },
  train: { shade: .32, wet: 1, mirror: 1, foc: 30, ap: 13, at: [58.8, 66, 2.6], to: [47, 160, 5], fov: 38, sx: .10, e: { at: [59.5, 54, 1.5], to: [47.4, 160, 4.4] }, bc: [9, 14, 90], br: 16, m: { ap: 9, at: [58.6, 66, 2.4], to: [50, 160, 4], fov: 54, sx: -.04, sy: .12, e: { at: [59.4, 54, 1.6] } }, zen: [.005, .012, .030], hor: [.036, .046, .068], glow: [.24, .085, .035], sun: [-.95, .3], stars: .5, up: [.026, .038, .064], moon: [.02, .028, .04], fog: .0005, ex: 1.2, lit: .42 },
  power: { shade: .26, wet: 1, mirror: 1, foc: 75, ap: 16, at: [-940, -1542, 1.7], to: [-977, -1436, 10], fov: 38, sx: .06, e: { at: [-954, -1502, 2.0], to: [-990, -1398, 12] }, m: { fov: 58, sx: 0, sy: .13, ap: 9 }, bc: [6, 14, 70], br: 18, stars: .7, fog: .0004, up: [.022, .036, .056], moon: [.060, .095, .135], glow: [.012, .014, .018], ex: 1.25, cloud: .35, lit: .40 },
  alarm: { shade: .3, foc: 460, ap: 130, at: [-150, -450, 128], to: [-420, 400, 30], fov: 38, sx: .06, e: { at: [-186, -350, 104], to: [-430, 420, 34] }, m: { at: [-150, -520, 170], to: [-400, 300, 10], fov: 56, sx: 0, sy: .02, e: { at: [-186, -420, 140], to: [-410, 330, 14] } }, power: 0, late: .25, sh: 1, seen: 0, stars: .9, zen: [.0016, .0034, .0070], hor: [.012, .020, .031], glow: [.010, .012, .016], up: [.018, .030, .048], moon: [.09, .135, .18], fog: .00016, ex: 1.35, cloud: .35, mist: .0012 },
  map: { shade: .12, foc: 540, ap: 430, at: [-440, -430, 158], to: [-350, 330, 6], fov: 31, sx: .08, e: { at: [-540, -400, 176], to: [-345, 330, 6] }, m: { ap: 260, at: [-450, -430, 230], to: [-360, 300, 0], fov: 50, sx: 0, sy: .02, e: { at: [-540, -400, 250], to: [-350, 300, 0] } }, map: 1, power: 1, late: 0, up: [.03, .035, .05], fog: .00005, ex: 1.1, train: 0, cone: 0 },
  hall: { shade: .28, wet: 1, mirror: 1, foc: 52, ap: 14, at: [-141, 72, 2.6], to: [-191, 118, 5], fov: 44, sx: .10, e: { at: [-149, 76, 1.5], to: [-194, 116, 5.4] }, m: { at: [-140, 70, 2.6], to: [-188, 114, 4], fov: 62, sx: 0, sy: .13, e: { at: [-147, 74, 1.6] } }, bc: [2, 12, 60], br: 14, hall: 1, lit: .34, fog: .0005, ex: 1.15 },
  walk: { shade: .25, mirror: 1, foc: 45, ap: 12, at: [673, -2048, 4], to: [728, -1619, 0], fov: 40, sx: .12, sy: .02, bc: [5, 3, 26], br: 7, m: { fov: 58, sx: 0, sy: .13 }, walk: 1, lit: .30, fog: .00022, mist: .0042, zen: [.004, .011, .026], hor: [.036, .050, .074], glow: [.10, .06, .07], sun: [.4, .9], stars: .9, up: [.032, .048, .074], moon: [.05, .075, .11], ex: 1.3 },
  over: { shade: 1, at: [-3500, -150, 44], to: [-1100, 400, 26], fov: 30, sx: 0, foc: 400, ap: 60, m: { fov: 48, sy: .06 }, zen: [.0022, .0052, .0115], hor: [.016, .025, .038], glow: [.020, .020, .026], sun: [.93, .30], up: [.018, .028, .044], moon: [.03, .045, .06], lit: .34, fog: .00012, mist: .003, ex: 1.25, bc: [9, 5, 52], br: 22 },
  dawn: { shade: .42, at: [-3500, -150, 44], to: [-1100, 400, 26], fov: 30, sx: 0, foc: 330, ap: 60, e: { at: [-3452, -139, 50], to: [-1100, 400, 40] }, m: { fov: 48, sy: .06 }, zen: [.055, .130, .310], hor: [.150, .195, .310], glow: [1.75, .80, .30], sun: [.93, .30], sune: .085, sunc: [8.4, 4.1, 1.7], disc: [8.4, 4.4, 2.0], stars: 0, cloud: 1, up: [.075, .135, .260], moon: [0, 0, 0], fog: .00003, mist: .012, hz: .62, lamp: .10, ex: .52, lit: .07, late: 1, bc: [3.2, 1.6, 26], br: 7, cone: 0 },
};
const SPEED = 26;                                             // електричка, м/с
const KEYS = ['zen', 'hor', 'glow', 'sun', 'stars', 'cloud', 'up', 'moon', 'fog', 'ex', 'lit', 'power', 'late', 'map', 'hall', 'sh', 'walk', 'loop', 'train', 'mirror', 'mist', 'hz', 'lamp', 'sune', 'sunc', 'disc', 'shade', 'blur', 'lead', 'wet', 'cut', 'cone', 'foc', 'ap', 'bc', 'br', 'seen', 'fov', 'sx', 'sy', 'at', 'to'];
const shot = (name, narrow, p = 0) => { const s = { sx: 0, sy: 0, ...NIGHT, ...SHOT[name] }, a = narrow && s.m ? { ...s, ...s.m, e: { ...s.e, ...s.m.e } } : s; return p > 0 && a.e ? { ...a, ...blend(a, { ...a, ...a.e }, p * p * (3 - 2 * p)) } : a; };
const blend = (a, b, t) => {
  const o = {}; for (const k of KEYS) o[k] = Array.isArray(a[k]) ? a[k].map((v, i) => mix(v, b[k][i], t)) : mix(a[k], b[k], t);
  if (a.sun[0] * b.sun[0] < 0) { const n = t < .5 ? a : b, k = Math.abs(1 - 2 * t); o.sun = n.sun; o.sune = n.sune; o.glow = n.glow.map((v) => v * k); }   // захід і схід - по різні боки, між ними темно
  const day = b.sunc[0] > a.sunc[0] ? b : a; if (day.sunc[0]) { o.sun = day.sun; o.sune = day.sune; }
  return o; };

export async function city(canvas, { onframe, still } = {}) {
  const gl = canvas.getContext('webgl2', { antialias: false, alpha: false, powerPreference: 'high-performance', preserveDrawingBuffer: !!still });
  if (!gl || !(gl.getExtension('EXT_color_buffer_float') || gl.getExtension('EXT_color_buffer_half_float'))) return null;
  const small = Math.min(innerWidth, innerHeight) < 700 || (navigator.hardwareConcurrency || 8) < 4;
  const [D, bmp] = await Promise.all([fetch(HOST + 'city.json?v=' + VER).then((r) => r.json()), fetch(HOST + 'trees.webp?v=' + VER).then((r) => r.blob()).then((b) => createImageBitmap(b, { premultiplyAlpha: 'none' }))]);
  const M = await new Promise((ok, no) => { const w = new Worker(HOST + 'mesh.js?v=' + VER); w.onerror = no; w.onmessage = (e) => { ok(e.data); w.terminate(); }; w.postMessage({ D, G: small ? 4.5 : 3, E, trees: small ? 46000 : 120000 }); });

  const prog = {}; const make = (k) => { const p = gl.createProgram(); S[k].forEach((src, i) => { const s = gl.createShader(i ? gl.FRAGMENT_SHADER : gl.VERTEX_SHADER); gl.shaderSource(s, src); gl.compileShader(s); gl.attachShader(p, s); s.src = k + i; }); gl.linkProgram(p); prog[k] = { p, u: {} }; };
  Object.keys(S).forEach(make);
  for (const k in prog) { const { p, u } = prog[k]; if (!gl.getProgramParameter(p, gl.LINK_STATUS)) { console.error(k, gl.getProgramInfoLog(p), gl.getAttachedShaders(p).map((s) => gl.getShaderInfoLog(s)).join('\n')); return null; } for (let i = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i--;) { const a = gl.getActiveUniform(p, i); u[a.name] = [gl.getUniformLocation(p, a.name), a.type]; } }
  let at = null; const use = (k) => { at = prog[k]; gl.useProgram(at.p); }, set = (n, v) => { const q = at.u[n]; if (!q) return; const [l, t] = q; n === 'uHd[0]' ? gl.uniform4fv(l, v) : t === gl.FLOAT ? gl.uniform1f(l, v) : t === gl.FLOAT_VEC2 ? gl.uniform2fv(l, v) : t === gl.FLOAT_VEC3 ? gl.uniform3fv(l, v) : t === gl.FLOAT_VEC4 ? gl.uniform4fv(l, v) : t === gl.FLOAT_MAT4 ? gl.uniformMatrix4fv(l, false, v) : gl.uniform1i(l, v); };
  const buf = (data, kind = gl.ARRAY_BUFFER, how = gl.STATIC_DRAW) => { const b = gl.createBuffer(); gl.bindBuffer(kind, b); gl.bufferData(kind, data, how); return b; }, vao = (f) => { const v = gl.createVertexArray(); gl.bindVertexArray(v); f(); gl.bindVertexArray(null); return v; }, attr = (i, n, t, nm, st, off) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, n, t, nm, st, off); };
  const vHouse = vao(() => { buf(M.v); attr(0, 3, gl.SHORT, false, 16, 0); attr(1, 1, gl.UNSIGNED_SHORT, false, 16, 6); attr(2, 1, gl.UNSIGNED_SHORT, false, 16, 8); attr(3, 3, gl.BYTE, true, 16, 10); attr(4, 3, gl.UNSIGNED_BYTE, false, 16, 13); buf(M.i, gl.ELEMENT_ARRAY_BUFFER); });
  const vFlat = vao(() => { buf(M.flat); attr(0, 2, gl.FLOAT, false, 20, 0); attr(1, 3, gl.FLOAT, false, 20, 8); });
  let bTree; const vTree = vao(() => { bTree = buf(M.trees); attr(0, 4, gl.FLOAT, false, 16, 0); gl.vertexAttribDivisor(0, 1); });
  const points = (n) => { const d = new Float32Array(n * 8), o = { d, n: 0 }; o.v = vao(() => { o.b = buf(d, gl.ARRAY_BUFFER, gl.DYNAMIC_DRAW); attr(0, 4, gl.FLOAT, false, 32, 0); attr(1, 4, gl.FLOAT, false, 32, 16); }); return o; };
  const lampP = points(M.lamps.length / 4); for (let i = 0; i < M.lamps.length; i += 4) { const big = M.lamps[i + 3]; lampP.d.set([M.lamps[i], M.lamps[i + 1], M.lamps[i + 2], big ? 6 : 4.4, ...(big ? [1, .56, .23, 7] : [1, .72, .43, 3.6])], i * 2); } lampP.n = M.lamps.length / 4; gl.bindBuffer(gl.ARRAY_BUFFER, lampP.b); gl.bufferData(gl.ARRAY_BUFFER, lampP.d, gl.STATIC_DRAW);
  const nl = M.lamps.length / 4, pd = new Float32Array(nl * 6); for (let i = 0; i < nl; i++) pd.set([M.lamps[i * 4], M.lamps[i * 4 + 1], 0, M.lamps[i * 4], M.lamps[i * 4 + 1], M.lamps[i * 4 + 2]], i * 6); const vPost = vao(() => { buf(pd); attr(0, 3, gl.FLOAT, false, 12, 0); });
  const vCone = vao(() => { buf(M.lamps); attr(0, 4, gl.FLOAT, false, 16, 0); gl.vertexAttribDivisor(0, 1); });
  const live = points(1600), vNone = gl.createVertexArray();
  const tex = (f) => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); f(); return t; }, par = (min, mag, wrap = gl.CLAMP_TO_EDGE) => { gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, min); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, mag); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, wrap); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, wrap); }, aniso = gl.getExtension('EXT_texture_filter_anisotropic');
  const tGround = tex(() => { gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, M.W, M.H, 0, gl.RGBA, gl.UNSIGNED_BYTE, M.tex); gl.generateMipmap(gl.TEXTURE_2D); par(gl.LINEAR_MIPMAP_LINEAR, gl.LINEAR); if (aniso) gl.texParameterf(gl.TEXTURE_2D, aniso.TEXTURE_MAX_ANISOTROPY_EXT, 8); });
  const tTree = tex(() => { gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE, bmp); gl.generateMipmap(gl.TEXTURE_2D); par(gl.LINEAR_MIPMAP_LINEAR, gl.LINEAR); });
  const depthTex = (n) => tex(() => { gl.texImage2D(gl.TEXTURE_2D, 0, gl.DEPTH_COMPONENT24, n, n, 0, gl.DEPTH_COMPONENT, gl.UNSIGNED_INT, null); par(gl.LINEAR, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_COMPARE_FUNC, gl.LEQUAL); });
  let tShadow = depthTex(1), sunM = new Float32Array(16), sunReady = false;
  const bird = heron(); let bBird; const vBird = vao(() => { bBird = buf(bird.v, gl.ARRAY_BUFFER, gl.DYNAMIC_DRAW); [3, 3, 3, 3].forEach((n, i) => attr(i, n, gl.FLOAT, false, bird.stride, i * 12)); buf(bird.idx, gl.ELEMENT_ARRAY_BUFFER); });
  const vBeam = vao(() => { buf(new Float32Array(D.sh.flatMap((q) => [q[0], q[1]]))); attr(0, 2, gl.FLOAT, false, 8, 0); gl.vertexAttribDivisor(0, 1); });
  M.v = M.i = M.tex = M.flat = null;

  // ── буфери кадру ──
  let W = 0, H = 0, msaa, scene, dofT, st0, st1, mir, chain = [], scale = still || Math.min(devicePixelRatio || 1, small ? 1.6 : 1.5, Math.sqrt(2.3e6 / (innerWidth * innerHeight))); const SM = Math.min(4, gl.getParameter(gl.MAX_SAMPLES));
  const target = (w, h) => { const t = tex(() => { gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA16F, w, h, 0, gl.RGBA, gl.HALF_FLOAT, null); par(gl.LINEAR, gl.LINEAR); }), f = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0); return { t, f, w, h }; }, drop = (x) => { gl.deleteTexture(x.t); gl.deleteFramebuffer(x.f); };
  const size = () => {
    const w = Math.max(2, Math.round(canvas.clientWidth * scale)), h = Math.max(2, Math.round(canvas.clientHeight * scale)); if (w === W && h === H) return; W = canvas.width = w; H = canvas.height = h;
    if (scene) { drop(scene); gl.deleteTexture(scene.d); [dofT, st0, st1].forEach(drop); chain.forEach(drop); gl.deleteFramebuffer(msaa.f); gl.deleteRenderbuffer(msaa.c); gl.deleteRenderbuffer(msaa.d); }
    if (mir) { drop(mir); gl.deleteRenderbuffer(mir.d); } mir = target(W >> 1, H >> 1); mir.d = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, mir.d); gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT24, mir.w, mir.h); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, mir.d);
    scene = target(W, H); scene.d = tex(() => { gl.texImage2D(gl.TEXTURE_2D, 0, gl.DEPTH_COMPONENT24, W, H, 0, gl.DEPTH_COMPONENT, gl.UNSIGNED_INT, null); par(gl.NEAREST, gl.NEAREST); }); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, scene.d, 0); dofT = target(W >> 1, H >> 1); st0 = target(Math.max(2, W >> 4), H >> 2); st1 = target(Math.max(2, W >> 4), H >> 2); chain = []; for (let i = 1, a = W, b = H; i < 7; i++) { a = Math.max(2, a >> 1); b = Math.max(2, b >> 1); chain.push(target(a, b)); }
    canvas.dataset.px = W + 'x' + H;
    msaa = { f: gl.createFramebuffer(), c: gl.createRenderbuffer(), d: gl.createRenderbuffer() }; gl.bindFramebuffer(gl.FRAMEBUFFER, msaa.f);
    gl.bindRenderbuffer(gl.RENDERBUFFER, msaa.c); gl.renderbufferStorageMultisample(gl.RENDERBUFFER, SM, gl.RGBA16F, W, H); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.RENDERBUFFER, msaa.c);
    gl.bindRenderbuffer(gl.RENDERBUFFER, msaa.d); gl.renderbufferStorageMultisample(gl.RENDERBUFFER, SM, gl.DEPTH_COMPONENT24, W, H); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, msaa.d);
  };

  // ── життя: поїзд і машини ──
  const api = { size: () => [canvas.clientWidth, canvas.clientHeight], shelters: D.sh, picked: null, you: null, scale: () => scale };
  const measure = (p) => { const s = [0]; for (let i = 1; i < p.length; i++) s.push(s[i - 1] + Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1])); return s; };
  const on = (l, d) => { let a = 0, b = l.s.length - 1; while (b - a > 1) { const m = (a + b) >> 1; l.s[m] > d ? b = m : a = m; } const t = (d - l.s[a]) / (l.s[b] - l.s[a] || 1), p = l.p[a], q = l.p[b], L = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1; return [mix(p[0], q[0], t), mix(p[1], q[1], t), (q[0] - p[0]) / L, (q[1] - p[1]) / L]; };
  const join = (X, Y) => {                                          // одна безперервна колія: зшити відрізки, що йдуть крізь станцію
    const seg = M.rail.map((p) => p.slice()), best = seg.reduce((a, p, i) => { const d = Math.min(...p.map((q) => Math.hypot(q[0] - X, q[1] - Y))); return d < a[0] ? [d, i] : a; }, [1e9, 0])[1]; let l = seg.splice(best, 1)[0];
    for (let g = 0; g < 60; g++) { let hit = false; for (let i = 0; i < seg.length; i++) for (const r of [seg[i], seg[i].slice().reverse()]) { const e = l.at(-1), s = l[0], n = l.length; const dir = (a, b) => { const L = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [(b[0] - a[0]) / L, (b[1] - a[1]) / L]; }, ok = (u, v) => u[0] * v[0] + u[1] * v[1] > .9; if (r.length < 2) continue; if (Math.hypot(e[0] - r[0][0], e[1] - r[0][1]) < 3 && ok(dir(l[n - 2], e), dir(r[0], r[1]))) { l = l.concat(r.slice(1)); seg.splice(i, 1); hit = true; break; } if (Math.hypot(s[0] - r.at(-1)[0], s[1] - r.at(-1)[1]) < 3 && ok(dir(r.at(-2), r.at(-1)), dir(s, l[1]))) { l = r.slice(0, -1).concat(l); seg.splice(i, 1); hit = true; break; } if (hit) break; } if (!hit) break; }
    return { p: l, s: measure(l) }; };
  api.lanes = M.lanes; const lines = [join(38, 214), join(75, 77)].map((l) => { if (l.p[0][1] < l.p.at(-1)[1] === (l.p[0][0] < 0)) l.near = 0; let b = 1e9, near = 0; l.p.forEach((q, i) => { const d = Math.hypot(q[0] - 95, q[1] + 150); if (d < b) b = d, near = l.s[i]; }); return { ...l, near }; }), track = lines[0]; let trainT = 0; // західна колія - на Київ, східна - від Києва
  // дроти над колією
  const wd = []; lines.forEach((L, li) => { const seg = (...a) => wd.push(...a); let prev = null; for (let d = L.near - 1700; d < L.near + 1700; d += 52) { if (d < 0 || d > L.s.at(-1)) continue; const q = on(L, d), nx = -q[3], ny = q[2], P = (o, z) => [q[0] + nx * o, q[1] + ny * o, z], now = [P(0, 5.8), P(0, 7)]; seg(...P(-3.4, 0), ...P(-3.4, 8.4)); seg(...P(-3.4, 7.8), ...P(0, 7)); seg(...P(-3.4, 5.9), ...P(0, 5.8)); if (prev) { seg(...prev[0], ...now[0]); let a = prev[1]; for (let i = 1; i <= 6; i++) { const t = i / 6, b = [mix(prev[1][0], now[1][0], t), mix(prev[1][1], now[1][1], t), 7 - 3 * t * (1 - t)]; seg(...a, ...b); a = b; } } prev = now; } });
  const vWire = vao(() => { buf(new Float32Array(wd)); attr(0, 3, gl.FLOAT, false, 12, 0); });
  // політ над річкою: справжнє русло, згладжене під камеру
  const river = (() => { const ps = D.riv.filter((q) => q[0]).map((q) => { const o = []; let x = 0, y = 0; for (let i = 0; i < q[1].length; i += 2) o.push([(x += q[1][i]) / 2, (y += q[1][i + 1]) / 2]); return o; }), start = ps.findIndex((q) => Math.hypot(q[0][0] - 637, q[0][1] + 3271) < 60); let l = ps.splice(start, 1)[0]; for (;;) { const e = l.at(-1), i = ps.findIndex((q) => Math.hypot(q[0][0] - e[0], q[0][1] - e[1]) < 80); if (i < 0) break; l = l.concat(ps.splice(i, 1)[0].slice(1)); } const L = { p: l, s: measure(l) }, n = Math.floor(L.s.at(-1) / 10), P = Array.from({ length: n }, (_, i) => on(L, i * 10)), sm = (w) => { const o = P.map((_, i) => { let x = 0, y = 0, k = 0; for (let j = Math.max(0, i - w); j <= Math.min(n - 1, i + w); j++) { const g = 1 - Math.abs(j - i) / (w + 1); x += P[j][0] * g; y += P[j][1] * g; k += g; } return [x / k, y / k]; }); return { p: o, s: measure(o) }; }; return { eye: sm(9), aim: sm(20) }; })();
  const cars = []; for (let i = 0; i < (small ? 260 : 520); i++) { let k = Math.random() * M.lanes.reduce((a, l) => a + l.s.at(-1), 0), j = 0; while (k > M.lanes[j].s.at(-1)) k -= M.lanes[j++].s.at(-1); cars.push({ l: M.lanes[j], d: k, v: 9 + Math.random() * 7, w: Math.random() < .5 ? 1 : -1 }); }
  const walkL = measure(M.walk).at(-1), loopL = measure(M.loop).at(-1);

  // ── кадр ──
  let t0 = performance.now(), time = 0, vp, eye, cam = null;
  const project = (x, y, z = 0) => { const q = [0, 1, 3].map((r) => vp[r] * x + vp[4 + r] * y + vp[8 + r] * z + vp[12 + r]); return q[2] > 1 ? [(q[0] / q[2] * .5 + .5) * canvas.clientWidth, (.5 - q[1] / q[2] * .5) * canvas.clientHeight, q[2]] : null; };
  const ray = (sx, sy) => { const f = norm(sub(cam.to, cam.at)), r = norm(cross(f, [0, 0, 1])), u = cross(r, f), th = Math.tan(cam.fov * Math.PI / 360), as = canvas.clientWidth / canvas.clientHeight, nx = sx / canvas.clientWidth * 2 - 1 - cam.sx * 2, ny = 1 - sy / canvas.clientHeight * 2 + cam.sy * 2, d = [0, 1, 2].map((i) => f[i] + r[i] * nx * th * as + u[i] * ny * th); if (d[2] > -.01) return null; const k = -eye[2] / d[2]; return [eye[0] + d[0] * k, eye[1] + d[1] * k]; };
  // u - секунди польоту; повертає кадр, що летить слідом за чаплею
  const START = 2130, flight = (u, narrow) => { const a = river.eye, L = a.s.at(-1) - 420, d = (START + u * 3.4) % L, e = on(a, d), k = d / a.s.at(-1), t = on(river.aim, clamp(k * river.aim.s.at(-1) + 210, 0, river.aim.s.at(-1) - 1)), F = api.fl, z = F.z + F.z * .10 * Math.sin(u * .13), a0 = F.yaw + (narrow ? .15 : 0) + .05 * Math.sin(u * .07), l = 300; return { at: [e[0], e[1], z], to: [e[0] + Math.cos(a0) * l, e[1] + Math.sin(a0) * l, z + F.tilt * l] }; };
  api.fl = { z: 5, yaw: 2.28, tilt: .01 };
  const wl = { p: M.walk, s: measure(M.walk) }, ws = (() => { const n = Math.floor(wl.s.at(-1) / 6), P = Array.from({ length: n }, (_, i) => on(wl, i * 6)), o = P.map((_, i) => { let x = 0, y = 0, k = 0; for (let j = Math.max(0, i - 6); j <= Math.min(n - 1, i + 6); j++) { const g = 7 - Math.abs(j - i); x += P[j][0] * g; y += P[j][1] * g; k += g; } return [x / k, y / k]; }); return { p: o, s: measure(o) }; })();
  const follow = (p, narrow) => { const F = api.wk, d = mix(F.a, F.b, p), k = ws.s.at(-1) / wl.s.at(-1), a = on(ws, (d - 16) * k), b = on(ws, (d + 75) * k); return { at: [a[0] - a[3] * F.off * (narrow ? 1.5 : 1), a[1] + a[2] * F.off * (narrow ? 1.5 : 1), F.z], to: [b[0], b[1], narrow ? 2 : 1.6], walk: (d + mix(6, 260, clamp(p / .55))) / wl.s.at(-1) }; };
  api.wk = { a: 6900, b: 7080, z: 3.2, off: 3 };
  Object.assign(api, { project, ray, flight, follow });

  const sunrise = (c) => {
    sunReady = true; const n = small ? 2048 : 4096, d = norm([c.sun[0], c.sun[1], c.sune]), r = norm([-d[1], d[0], 0]), u = cross(d, r), C = [150, 0, 0], R = 2500, U = R * d[2] / Math.hypot(...d) + 90, Z = R * 1.15; gl.deleteTexture(tShadow); gl.activeTexture(gl.TEXTURE3); tShadow = depthTex(n);
    sunM = new Float32Array([r[0] / R, u[0] / U, -d[0] / Z, 0, r[1] / R, u[1] / U, -d[1] / Z, 0, r[2] / R, u[2] / U, -d[2] / Z, 0, -dot(r, C) / R, -dot(u, C) / U, dot(d, C) / Z, 1]);
    const f = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, tShadow, 0); gl.drawBuffers([gl.NONE]); gl.bindTexture(gl.TEXTURE_2D, null); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, tTree); gl.viewport(0, 0, n, n); gl.enable(gl.DEPTH_TEST); gl.depthMask(true); gl.disable(gl.BLEND); gl.clear(gl.DEPTH_BUFFER_BIT);
    use('shHouse'); set('uVP', sunM); gl.bindVertexArray(vHouse); const l = M.cells.at(-1); gl.drawElements(gl.TRIANGLES, l.i + l.n, gl.UNSIGNED_INT, 0);
    use('shTree'); set('uVP', sunM); set('uTree', 1); set('uMap', 0); set('uRight', r); set('uEye', [C[0] + d[0] * 1e5, C[1] + d[1] * 1e5, d[2] * 1e5]); gl.bindVertexArray(vTree); gl.bindBuffer(gl.ARRAY_BUFFER, bTree); gl.vertexAttribPointer(0, 4, gl.FLOAT, false, 16, 0); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, M.trees.length / 4); gl.deleteFramebuffer(f);
  };
  const place = (c, t, f, r, u) => {                            // чапля в осях камери: веде вперед або кружляє
    const nar = W / H < .9, fh = norm([f[0], f[1], 0]), k = c.lead, lp = nar ? [.16 + .16 * Math.sin(t * .31), .12 + .14 * Math.sin(t * .43), 6.6] : [1.30 + .22 * Math.sin(t * .23), -.10 + .16 * Math.sin(t * .37), 5.4 + .4 * Math.sin(t * .19)], a = t * .30, o = [c.bc[0] * (nar ? .3 : 1), c.bc[1], c.bc[2]];
    const off = [0, 1, 2].map((i) => mix(r[i] * o[0] + u[i] * o[1] + f[i] * o[2] + (r[i] * Math.cos(a) + fh[i] * Math.sin(a)) * c.br, r[i] * lp[0] + u[i] * lp[1] + f[i] * lp[2], k)), hd = norm([0, 1, 2].map((i) => mix(-r[i] * Math.sin(a) + fh[i] * Math.cos(a), fh[i] - r[i] * (.34 + .08 * Math.cos(t * .23)), k))), bank = mix(.42, -.16 * Math.cos(t * .23), k), sd = norm(cross([0, 0, 1], hd)), up = cross(hd, sd), cb = Math.cos(bank), sb = Math.sin(bank), S2 = [0, 1, 2].map((i) => sd[i] * cb + up[i] * sb), U2 = [0, 1, 2].map((i) => up[i] * cb - sd[i] * sb), gl2 = clamp((Math.sin(t * .42) - .55) * 5), ph = t * 7.2; bird.pose(ph, gl2); const P = [0, 1, 2].map((i) => c.at[i] + off[i] - U2[i] * .05 * Math.sin(ph) * (1 - gl2));
    return new Float32Array([...hd, 0, ...S2, 0, ...U2, 0, ...P, 1]);
  };
  const draw = (c, dt) => {
    size(); time += dt; cam = c; const as = W / H, f = norm(sub(c.to, c.at)), r = norm(cross(f, [0, 0, 1])), u = cross(r, f), th = Math.tan(c.fov * Math.PI / 360), n = 1, fr = 60000; eye = c.at;
    const V = [r[0], u[0], -f[0], 0, r[1], u[1], -f[1], 0, r[2], u[2], -f[2], 0, -dot(r, eye), -dot(u, eye), dot(f, eye), 1], P = [1 / (th * as), 0, 0, 0, 0, 1 / th, 0, 0, -c.sx * 2, -c.sy * 2, -(fr + n) / (fr - n), -1, 0, 0, -2 * fr * n / (fr - n), 0]; vp = mul(P, V);
    // промені кутів екрана для неба: зворотна матриця з тих самих осей
    const inv = (() => { const o = new Float32Array(16), ax = th * as, ay = th; const col = (i, v, w) => { o[i * 4] = v[0]; o[i * 4 + 1] = v[1]; o[i * 4 + 2] = v[2]; o[i * 4 + 3] = w; }; col(0, r.map((v) => v * ax), 0); col(1, u.map((v) => v * ay), 0); col(2, [0, 0, 0], 0); col(3, [0, 1, 2].map((i) => eye[i] + f[i] - c.sx * 2 * r[i] * ax - c.sy * 2 * u[i] * ay), 1); return o; })();
    const planes = [[0, 1], [0, -1], [1, 1], [1, -1]].map(([k, s]) => [0, 1, 2, 3].map((i) => vp[i * 4 + 3] + s * vp[i * 4 + k])); planes.push([0, 1, 2, 3].map((i) => vp[i * 4 + 3]));
    const seen = (b, z) => planes.every((p) => p[0] * (p[0] > 0 ? b[2] : b[0]) + p[1] * (p[1] > 0 ? b[3] : b[1]) + p[2] * (p[2] > 0 ? z : 0) + p[3] > 0);
    let view = vp, flip = 1; const base = () => { set('uVP', view); set('uFlip', flip); set('uMirror', c.mirror > .02 ? 1 : 0); set('uRes', [W, H]); set('uRefl', 2); set('uInv', inv); set('uEye', eye); set('uFog', c.fog); set('uMist', c.mist); set('uLamp', c.lamp); set('uWet', c.wet); set('uCut', c.cut); set('uHz', c.hz); set('uSunE', c.sune); set('uSunC', c.sunc); set('uDisc', c.disc); set('uShadow', 3); if (at.u.uSM) set('uSM', sunM); set('uSeen', c.seen); set('uHd[0]', hd); set('uPower', c.power); set('uMap', c.map); set('uLate', c.late); set('uExt', E); set('uTex', 0); set('uZen', c.zen); set('uHor', c.hor); set('uGlow', c.glow); set('uSun', [...c.sun, 0]); set('uStars', c.stars * (1 - c.map)); set('uCloud', c.cloud); set('uTime', time); set('uUp', c.up); set('uMoon', c.moon); set('uMoonD', norm([c.sun[0], c.sun[1], .42])); set('uLit', c.lit); set('uHall', M.hall); set('uHallOn', c.hall); set('uTree', 1); set('uRight', r); };
    if (c.sunc[0] > .004 && !sunReady) { size(); sunrise({ ...NIGHT, ...SHOT.dawn }); }
    const bm = c.seen > .02 && c.map < .5 ? place(c, time, f, r, u) : null; if (bm) { gl.bindBuffer(gl.ARRAY_BUFFER, bBird); gl.bufferSubData(gl.ARRAY_BUFFER, 0, bird.v); }
    const fly = () => { if (!bm) return; gl.enable(gl.SAMPLE_ALPHA_TO_COVERAGE); gl.bindVertexArray(vBird); use('bird'); base(); set('uM', bm); gl.drawElements(gl.TRIANGLES, bird.idx.length, gl.UNSIGNED_SHORT, 0); gl.disable(gl.SAMPLE_ALPHA_TO_COVERAGE); };
    trainT += dt; const trains = [[lines[1], 0], [lines[1], -500], [lines[1], -1000], [lines[0], -300]].map(([l, off]) => ({ l, h: l.near + ((((trainT * SPEED + off + 900) % 1500) + 1500) % 1500) - 900 })), hd = trains.flatMap(({ l, h }) => { const q = on(l, clamp(h, 0, l.s.at(-1))); return [q[0] + q[2] * 11, q[1] + q[3] * 11, q[2], q[3]]; });
    live.n = 0; const add = (x, y, z, s, R, G, B, k) => { if (live.n < 1600) live.d.set([x, y, z, s, R, G, B, k], live.n++ * 8); };
    for (const k of cars) { k.d += k.v * k.w * dt; const L = k.l.s.at(-1); if (k.d < 0 || k.d > L) k.d = k.w > 0 ? 0 : L; const q = on(k.l, clamp(k.d, 0, L)), x = q[0] + q[3] * 2.3 * k.w, y = q[1] - q[2] * 2.3 * k.w, face = (eye[0] - x) * q[2] * k.w + (eye[1] - y) * q[3] * k.w > 0, m = 1 - c.map; face ? add(x, y, .9, 3.6, 1, .92, .78, 7 * m) : add(x, y, 1, 2.6, 1, .07, .03, 4 * m); }
    if (c.train > .02) for (const { l, h } of trains) { const q = on(l, clamp(h, 0, l.s.at(-1))), hx = q[0] + q[2] * 10.8, hy = q[1] + q[3] * 10.8, face = clamp(dot(norm(sub(eye, [hx, hy, 3])), [q[2], q[3], 0])); add(hx, hy, 1.6, 22, 1, .9, .7, .15 + 1.5 * face * face * face); }
    if (c.sh > .01) for (const s of D.sh) { const p = api.picked === s ? 2.2 : 1; add(s[0], s[1], 9, 34, 1, .66, .22, 3.2 * c.sh * p); add(s[0], s[1], 9, 120, 1, .55, .16, .10 * c.sh * p); }
    gl.bindBuffer(gl.ARRAY_BUFFER, live.b); gl.bufferSubData(gl.ARRAY_BUFFER, 0, live.d.subarray(0, live.n * 8));
    const ride = () => { if (c.train < .02) return; gl.bindVertexArray(vNone); use('box'); base(); set('uBlur', still ? .3 : SPEED / 60); for (const { l, h } of trains) for (let i = 0; i < 8; i++) { const d = h - i * 21.8; if (d < 5 || d > l.s.at(-1) - 5) continue; const q = on(l, d); set('uCar', q); set('uSize', [10.5, 1.6, 1.82]); set('uHead', i ? 0 : 1); set('uCarN', i); gl.drawArrays(gl.TRIANGLES, 0, 36); } };
    const forest = () => { gl.enable(gl.SAMPLE_ALPHA_TO_COVERAGE); gl.bindVertexArray(vTree); gl.bindBuffer(gl.ARRAY_BUFFER, bTree); use('tree'); base(); for (const q of M.groves) if (seen(q.b, q.z)) { gl.vertexAttribPointer(0, 4, gl.FLOAT, false, 16, q.i * 16); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, q.n); } gl.disable(gl.SAMPLE_ALPHA_TO_COVERAGE); };
    gl.activeTexture(gl.TEXTURE3); gl.bindTexture(gl.TEXTURE_2D, tShadow); gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, null);
    if (c.mirror > .02) {
      view = mul(vp, [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1]); flip = -1; gl.bindFramebuffer(gl.FRAMEBUFFER, mir.f); gl.viewport(0, 0, mir.w, mir.h); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tGround); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, tTree); gl.depthMask(true); gl.clear(gl.DEPTH_BUFFER_BIT); gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND); gl.bindVertexArray(vNone); use('sky'); base(); gl.drawArrays(gl.TRIANGLES, 0, 3);
      gl.enable(gl.DEPTH_TEST); gl.bindVertexArray(vHouse); use('house'); base(); for (const q of M.cells) if (seen(q.b, q.z)) gl.drawElements(gl.TRIANGLES, q.n, gl.UNSIGNED_INT, q.i * 4); ride(); forest(); fly();
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.depthMask(false); use('dot'); base(); set('uPx', mir.h / (2 * th)); set('uMin', 1.2); set('uAll', 0); gl.bindVertexArray(lampP.v); gl.drawArrays(gl.POINTS, 0, lampP.n); set('uAll', 1); gl.bindVertexArray(live.v); gl.drawArrays(gl.POINTS, 0, live.n); gl.depthMask(true); view = vp; flip = 1; gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, mir.t);
    }
    gl.bindFramebuffer(gl.FRAMEBUFFER, msaa.f); gl.viewport(0, 0, W, H); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tGround); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, tTree);
    gl.clear(gl.DEPTH_BUFFER_BIT); gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND); gl.bindVertexArray(vNone);
    use('sky'); base(); gl.drawArrays(gl.TRIANGLES, 0, 3);
    use('ground'); base(); gl.drawArrays(gl.TRIANGLES, 0, 3);
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.bindVertexArray(vFlat); use('flat'); base(); for (const k of ['water', 'roads', 'rail']) gl.drawArrays(gl.TRIANGLES, ...M.range[k]);
    if (c.walk > .003) { set('uCol', [1.0, .58, .24]); set('uDraw', walkL * c.walk); gl.drawArrays(gl.TRIANGLES, ...M.range.walk); } if (c.loop > .003) { set('uCol', [1.0, .58, .24]); set('uDraw', loopL * c.loop); gl.drawArrays(gl.TRIANGLES, ...M.range.loop); }
    gl.disable(gl.BLEND); gl.enable(gl.DEPTH_TEST); gl.depthMask(true); gl.bindVertexArray(vHouse); use('house'); base(); for (const q of M.cells) if (seen(q.b, q.z)) gl.drawElements(gl.TRIANGLES, q.n, gl.UNSIGNED_INT, q.i * 4);
    // дерева
    ride(); if (c.map < .98) forest(); fly();
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.depthMask(false);
    gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.bindVertexArray(vPost); use('post'); base(); gl.drawArrays(gl.LINES, 0, nl * 2); gl.bindVertexArray(vWire); gl.drawArrays(gl.LINES, 0, wd.length / 3); gl.blendFunc(gl.ONE, gl.ONE); use('dot'); base(); set('uPx', H / (2 * th)); set('uMin', 1.6 * scale);
    gl.bindVertexArray(lampP.v); set('uAll', 0); if (c.map < .98) { set('uFog', c.fog); gl.drawArrays(gl.POINTS, 0, lampP.n); }
    if (c.sh > .01) { use('beam'); base(); set('uK', .55 * c.sh); gl.bindVertexArray(vBeam); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, D.sh.length); use('dot'); base(); set('uPx', H / (2 * th)); }
    if (c.cone > .01 && c.map < .98) { use('cone'); base(); set('uK', c.cone * .16 * c.power * c.lamp); gl.bindVertexArray(vCone); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, nl); use('dot'); base(); set('uPx', H / (2 * th)); }
    gl.bindVertexArray(live.v); set('uAll', 1); set('uMin', 2 * scale); gl.drawArrays(gl.POINTS, 0, live.n);
    gl.depthMask(true); gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND); gl.bindVertexArray(vNone);
    gl.bindFramebuffer(gl.READ_FRAMEBUFFER, msaa.f); gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, scene.f); gl.blitFramebuffer(0, 0, W, H, 0, 0, W, H, gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT, gl.NEAREST); gl.bindFramebuffer(gl.READ_FRAMEBUFFER, msaa.f); gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER, [gl.COLOR_ATTACHMENT0, gl.DEPTH_ATTACHMENT]);
    // сяйво
    gl.activeTexture(gl.TEXTURE0); use('down'); set('t', 0); let src = scene; chain.forEach((d, i) => { gl.bindFramebuffer(gl.FRAMEBUFFER, d.f); gl.viewport(0, 0, d.w, d.h); gl.bindTexture(gl.TEXTURE_2D, src.t); set('px', [1 / src.w, 1 / src.h]); set('first', i ? 0 : 1); gl.drawArrays(gl.TRIANGLES, 0, 3); src = d; });
    const unit = (i, t) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, t); }, quad = (d) => { gl.bindFramebuffer(gl.FRAMEBUFFER, d.f); gl.viewport(0, 0, d.w, d.h); gl.drawArrays(gl.TRIANGLES, 0, 3); }, soft = c.ap > .01 && c.blur < .98;
    if (soft) { use('dof'); set('t', 0); set('t1', 1); set('dep', 2); unit(2, scene.d); unit(1, chain[1].t); unit(0, chain[0].t); set('px', [1 / dofT.w, 1 / dofT.h]); set('foc', c.foc); set('ap', c.ap); set('maxr', dofT.h * .024); quad(dofT); }
    use('streak'); set('t', 0); unit(0, chain[1].t); set('first', 1); set('px', [2 / chain[1].w, 0]); quad(st0); unit(0, st0.t); set('first', 0); set('px', [1.9 / st0.w, 0]); quad(st1);
    use('up'); set('t', 0); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); for (let i = chain.length - 1; i > 0; i--) { const d = chain[i - 1]; gl.bindFramebuffer(gl.FRAMEBUFFER, d.f); gl.viewport(0, 0, d.w, d.h); gl.bindTexture(gl.TEXTURE_2D, chain[i].t); set('px', [1 / chain[i].w, 1 / chain[i].h]); set('k', .82); gl.drawArrays(gl.TRIANGLES, 0, 3); } gl.disable(gl.BLEND);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, W, H); use('out'); set('t', 0); set('b', 1); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, chain[0].t); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, scene.t); set('exposure', c.ex * 1.55); set('bloom', .060); set('seed', still ? 1 : (time * 60) % 97); set('shade', c.shade); set('blur', c.blur); set('dq', 2); set('sq', 3); set('dk', soft ? 1 : 0); set('sk', still ? .5 : .5); unit(2, dofT.t); unit(3, st1.t); unit(0, scene.t); set('grain', still ? 0 : 1); set('text', as < .9 ? [.30, .66, .12, 1] : [.40, 1.02, 1.18, 1.15]); gl.drawArrays(gl.TRIANGLES, 0, 3);
  };
  api.prepare = () => { if (!sunReady) { size(); sunrise({ ...NIGHT, ...SHOT.dawn }); } }; api.home = M.homes; api.hall = [-187.6, 128, 9]; api.draw = draw; api.shot = shot; api.blend = blend; api.gl = gl; api.lines = lines; api.arrive = (t = 0) => { trainT = t; }; api.walk = { p: M.walk, s: measure(M.walk) }; api.on = on;
  api.cost = (c) => { const px = new Uint8Array(4), a = performance.now(); for (let i = 0; i < 12; i++) { draw(c, .016); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); } return (performance.now() - a) / 12; };
  api.slower = () => { if (scale > .62) { scale = Math.max(.62, scale * .84); return true; } return false; };
  return api;
}
export { shot, blend, clamp, ease, mix, SHOT };
