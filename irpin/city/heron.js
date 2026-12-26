// Чапля, що веде крізь місто. Сітка й мах крил рахуються на місці: тіло - кільця вздовж хребта, крило - вигнута поверхня, пальці й край пір'я вирізає шейдер.
const NS = 30, NC = 8, SEG = 14, TAU = Math.PI * 2;
// x уперед, z угору, метри: [x, z, півширина, піввисота, частина] 0 хвіст/спина, 1 шия, 2 голова, 3 дзьоб
const BODY = [[-.60, .018, .055, .004, 0], [-.52, .018, .085, .012, 0], [-.42, .012, .078, .030, 0], [-.30, .004, .072, .055, 0], [-.16, 0, .092, .080, 0], [0, 0, .106, .098, 0], [.13, -.008, .098, .100, 0], [.22, -.030, .070, .094, 1], [.29, -.055, .046, .082, 1], [.345, -.050, .038, .066, 1], [.385, -.008, .035, .056, 1], [.42, .036, .034, .042, 2], [.46, .056, .035, .035, 2], [.50, .057, .031, .030, 2], [.535, .050, .021, .020, 2], [.56, .046, .013, .013, 3], [.62, .040, .009, .009, 3], [.70, .033, .001, .001, 3]];
const mixc = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t), st = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
const GREY = [.20, .235, .295], PALE = [.42, .44, .46], WHITE = [.66, .66, .65], INK = [.022, .024, .032], BILL = [.62, .36, .07], LEG = [.085, .075, .06];

export function heron() {
  const nb = BODY.length * SEG, nw = (NS + 1) * (NC + 1), legs = 2, nl = legs * 2 * 5, N = nb + nw * 2 + nl, F = 12, v = new Float32Array(N * F), idx = [];
  const put = (i, x, y, z, nx, ny, nz, c, a, b, k) => v.set([x, y, z, nx, ny, nz, ...c, a, b, k], i * F);
  BODY.forEach(([x, z, w, h, part], i) => { for (let j = 0; j < SEG; j++) { const a = j / SEG * TAU, c = Math.cos(a), s = Math.sin(a), up = s; let col = part === 0 ? mixc(PALE, GREY, st(-.75, -.15, up)) : part === 1 ? mixc(WHITE, [.50, .50, .50], st(.2, .95, up)) : part === 2 ? (Math.abs(s - .42) < .34 ? INK : WHITE) : BILL; if (part === 1 && s < -.75) col = [.16, .16, .18]; put(i * SEG + j, x, c * w, z + s * h, 0, c / Math.max(w, .01) * .05, s / Math.max(h, .01) * .05, col, x, j / SEG, 0); if (i) { const p = (i - 1) * SEG, q = i * SEG, k = (j + 1) % SEG; idx.push(p + j, q + j, q + k, p + j, q + k, p + k); } } });
  for (let l = 0; l < legs; l++) { const y = l ? .024 : -.024, b = nb + nw * 2 + l * 10; for (let e = 0; e < 2; e++) for (let j = 0; j < 5; j++) { const a = j / 5 * TAU, r = e ? .006 : .010; put(b + e * 5 + j, e ? -1.02 : -.40, y + Math.cos(a) * r, (e ? -.012 : -.035) + Math.sin(a) * r, 0, Math.cos(a), Math.sin(a), LEG, 0, 0, 0); if (e) { const k = (j + 1) % 5; idx.push(b + j, b + 5 + j, b + 5 + k, b + j, b + 5 + k, b + k); } } }
  for (let w = 0; w < 2; w++) { const o = nb + w * nw; for (let i = 0; i < NS; i++) for (let j = 0; j < NC; j++) { const a = o + i * (NC + 1) + j, b = a + NC + 1; idx.push(a, b, b + 1, a, b + 1, a + 1); } }
  const chord = (s) => .30 + .075 * Math.sin(Math.PI * Math.min(1, s / .62)) - .13 * st(.55, .98, s), lead = (s) => .13 + .105 * Math.sin(Math.PI * Math.min(1, s / .86)) - .13 * st(.80, 1, s) * (s - .5);
  const pose = (p, glide) => {
    const g = 1 - glide, f1 = .14 + g * .56 * Math.sin(p), f2 = -.16 + g * (.40 * Math.sin(p - 1.0) - .14), f3 = .10 + g * .30 * Math.sin(p - 1.9), tw = .04 + g * .30 * Math.cos(p), sw = .05 + g * .10 * Math.max(0, Math.cos(p)), L = .96 * (1 - g * .06 * Math.max(0, Math.cos(p)));
    for (let w = 0; w < 2; w++) {
      const side = w ? -1 : 1, o = nb + w * nw; let y = .055, z = .045;
      for (let i = 0; i <= NS; i++) {
        const s = i / NS, a = f1 * st(0, .16, s) + f2 * st(.26, .56, s) + f3 * st(.62, 1, s), ca = Math.cos(a), sa = Math.sin(a), c = chord(s), x0 = lead(s) - sw * s * s, t = tw * st(.1, 1, s);
        for (let j = 0; j <= NC; j++) { const q = j / NC, n = c * (.34 * Math.sqrt(q) * (1 - q)) - q * c * Math.sin(t), k = (o + i * (NC + 1) + j) * F; v[k] = x0 - q * c * Math.cos(t); v[k + 1] = side * (y - sa * n); v[k + 2] = z + ca * n; v[k + 9] = s; v[k + 10] = q; v[k + 11] = 1; v[k + 6] = GREY[0]; v[k + 7] = GREY[1]; v[k + 8] = GREY[2]; }
        y += ca * L / NS; z += sa * L / NS;
      }
      for (let i = 0; i <= NS; i++) for (let j = 0; j <= NC; j++) { const P = (m, n) => (o + Math.min(NS, Math.max(0, m)) * (NC + 1) + Math.min(NC, Math.max(0, n))) * F, a = P(i - 1, j), b = P(i + 1, j), c = P(i, j - 1), d = P(i, j + 1), ux = v[b] - v[a], uy = v[b + 1] - v[a + 1], uz = v[b + 2] - v[a + 2], wx = v[d] - v[c], wy = v[d + 1] - v[c + 1], wz = v[d + 2] - v[c + 2]; let nx = uy * wz - uz * wy, ny = uz * wx - ux * wz, nz = ux * wy - uy * wx; if (nz < 0) nx = -nx, ny = -ny, nz = -nz; const l = Math.hypot(nx, ny, nz) || 1, k = P(i, j); v[k + 3] = nx / l; v[k + 4] = ny / l; v[k + 5] = nz / l; }
    }
    return v;
  };
  pose(0, 0); return { v, idx: new Uint16Array(idx), stride: F * 4, pose };
}
export const VS = `layout(location=0) in vec3 a;layout(location=1) in vec3 n;layout(location=2) in vec3 c;layout(location=3) in vec3 t;uniform mat4 uM;out vec3 w,N,C,T;
void main(){vec4 q=uM*vec4(a,1.);w=q.xyz;N=mat3(uM)*n;C=c;T=t;gl_Position=uVP*q;}`;
export const FRAG = `in vec3 w,N,C,T;out vec4 o;uniform vec3 uUp,uMoon,uMoonD,uSide;uniform float uSeen;
void main(){vec3 n=normalize(N),v=normalize(uEye-w);bool under=dot(n,v)<0.;if(under)n=-n;vec3 al=C;float a=1.,thin=0.;
  if(T.z<.5&&T.x!=0.){float ring=T.x*26.+sin(T.y*56.5)*.35,sc=fract(ring);al*=.74+.30*sc+.10*sin(T.y*56.5);}
  if(T.z>.5){float s=T.x,q=T.y;thin=1.;
    float k=q*6.,f=floor(k),g=abs(fract(k)-.5),endS=1.-.040*abs(f-1.6)-.012*f;float cut=smoothstep(.70,.97,s);float wd=.5-.40*cut*cut;
    float aa=fwidth(g)+.02;a=mix(1.,1.-smoothstep(wd-aa,wd+aa,g),step(.72,s));a*=1.-smoothstep(endS-.02,endS,s);
    float tr=1.-.055*pow(abs(sin(s*3.14159*19.)),.7);a*=1.-smoothstep(tr-.03,tr,q);
    float fl=smoothstep(.44,.52,q+.03*sin(s*60.))+smoothstep(.62,.70,s);fl=clamp(fl,0.,1.);
    float bar=.82+.18*smoothstep(.0,.35,abs(fract(s>.7?k:s*19.)-.5));float sc=.86+.14*sin(s*95.+q*22.)*sin(q*46.);
    vec3 cov=C*sc,dark=vec3(.040,.046,.062)*bar;if(under){cov=vec3(.30,.32,.35)*sc;dark=vec3(.085,.092,.108)*bar;}
    al=mix(cov,dark,fl);al=mix(al,vec3(.50),smoothstep(.07,.03,q)*smoothstep(.22,.34,s)*(1.-smoothstep(.5,.62,s)));
  }
  if(a<.04)discard;
  float hem=.55+.45*n.z,sun=max(dot(n,normalize(vec3(uSun.xy,.10))),0.),rim=pow(1.-max(dot(n,v),0.),3.);
  vec3 L=uUp*(.45+1.0*hem)+uMoon*(.3+.9*max(dot(n,uMoonD),0.))+uGlow*(sun*.20+rim*.55*max(dot(-v,normalize(vec3(uSun.xy,.06)))*1.2,0.))+lampAt(w.xy)*(.35+.65*(1.-hem))*exp(-max(w.z-6.,0.)/26.);
  L+=uGlow*thin*.30*max(dot(-v,normalize(vec3(uSun.xy,.06))),0.);
  #ifdef SUN
  L+=sunAt(w,n);
  #endif
  L=mix(L,vec3(dot(L,vec3(.3,.5,.2))),.45);vec3 c=al*L*1.25;o=vec4(haze(c,w),a*uSeen);}`;
