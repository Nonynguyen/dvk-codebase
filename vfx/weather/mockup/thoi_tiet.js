// Mưa và mặt ướt vẽ lên cảnh thật chụp từ Unreal. Đơn vị cm, trục như Unreal (Z lên).
const CHUNG = `#version 300 es
precision highp float; precision highp int; precision highp sampler2D;
uniform sampler2D N0,N1,N2,HH,PN,TR; uniform vec3 L,F,R,U,TC,sky0,sky1,sky2,Nang; uniform vec2 tanF; uniform float trRong,trZ,xop,t;
uniform float mua,gio,uot,vung,suong,amu,chop,toi; uniform float gt,wt; uniform vec2 huong; uniform vec4 set_;
float h1(float n){return fract(sin(n)*43758.5453);} float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec3 h3(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yxz+33.33);return fract((q.xxy+q.yzz)*q.zyx);}
float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*no(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.3;a*=.5;}return s/.9375;}
float sau(vec2 uv){vec2 a=texelFetch(HH,ivec2(clamp(uv,0.,.99999)*vec2(textureSize(HH,0))),0).rg;return 20.*pow(10000.,(a.r*65280.+a.g*255.)/65535.);}
vec3 viTri(vec2 uv,float d){vec2 s=vec2(uv.x*2.-1.,1.-uv.y*2.)*tanF;return L+d*(F+R*s.x+U*s.y);}
vec3 chieu(vec3 p){p-=L;float z=dot(p,F);return vec3(vec2(dot(p,R),-dot(p,U))/(z*tanF)*.5+.5,z);}
vec3 phap(vec2 uv,out float m){vec3 a=texelFetch(PN,ivec2(clamp(uv,0.,.99999)*vec2(textureSize(PN,0))),0).rgb;m=a.b;vec2 o=a.rg*2.-1.;vec3 n=vec3(o,1.-abs(o.x)-abs(o.y));if(n.z<0.)n.xy=(1.-abs(n.yx))*vec2(n.x>=0.?1.:-1.,n.y>=0.?1.:-1.);return normalize(n);}
// độ cao vật cao nhất tại xy: mưa rơi từ trên xuống không tới được chỗ thấp hơn
float mai(vec2 xy){vec2 e=xy-TC.xy,f=normalize(F.xy);vec2 q=vec2(dot(e,vec2(-f.y,f.x)),-dot(e,f))/trRong+.5;if(any(lessThan(q,vec2(0)))||any(greaterThan(q,vec2(1))))return -1e5;vec2 a=texelFetch(TR,ivec2(q*2047.),0).rg;return trZ-12000.*(a.r*65280.+a.g*255.)/65535.;}
float ho(vec3 p){float s=0.;for(int i=0;i<8;i++){float a=float(i)*2.4,r=8.+float(i)*9.;s+=step(mai(p.xy+vec2(cos(a),sin(a))*r-huong*gio*r*.4),p.z+28.);}return mix(xop,1.,s/8.);}
vec3 lin(vec3 c){return pow(c,vec3(2.2));}
vec3 nen(vec2 uv,float l){return mix(lin(textureLod(N0,uv,l).rgb),lin(textureLod(N1,uv,l).rgb),amu)*(1.-toi)+lin(textureLod(N2,uv,l).rgb)*chop;}
vec3 troiTB(){return mix(sky0,sky1,amu)*(1.-toi)+sky2*chop;}
`;
const VS_FULL = `#version 300 es
out vec2 uv;void main(){vec2 p=vec2(gl_VertexID&1,gl_VertexID>>1)*2.;uv=vec2(p.x,1.-p.y);gl_Position=vec4(p*2.-1.,0,1);}`;
const FS_CANH = CHUNG + `
in vec2 uv; out vec4 ra;
// vòng gợn do hạt mưa rơi xuống nước
vec2 gon(vec2 x,float sl){vec2 g=vec2(0);for(int k=0;k<5;k++){float fk=float(k);vec2 q=x*(1.+.17*fk)+fk*vec2(3.7,8.1),i=floor(q),f=fract(q);float t2=t*1.5+h2(i+fk*17.)*7.;vec3 h=h3(i+floor(t2)*13.7+fk*31.);if(h.z>sl)continue;float u=fract(t2);vec2 e=f-.5-(h.xy-.5)*.4;float d=length(e),w=d-u*.3;g+=e/max(d,.01)*sin(w*75.)*smoothstep(.075,0.,abs(w))*(1.-u)*(1.-u);}return g;}
vec3 soi(vec3 p,vec3 r,float nhamR,float nhieu){ // phản chiếu theo màn hình, trượt thì lấy màu trời
 vec3 tr=troiTB()*mix(.75,1.15,clamp(r.z*1.5,0.,1.)); float s=6.+length(p-L)*.012,b=s*(.3+nhieu),bt=0.; vec3 kq=tr; float dx=0.;
 for(int i=0;i<34;i++){vec3 c=chieu(p+r*b);if(c.z<15.||c.x<0.||c.x>1.||c.y<0.||c.y>1.){ if(c.y<0.&&c.z>15.){vec2 q=vec2(clamp(c.x,.02,.98),.03);if(sau(q)>1.5e5)kq=mix(nen(q,5.),tr,.4);} break;}
  float d=sau(c.xy);
  if(c.z>d+1.&&d<1.5e5){ if(c.z-d<max(40.,(b-bt)*2.5)){float a=bt,e=b;for(int j=0;j<5;j++){float m=(a+e)*.5;vec3 cm=chieu(p+r*m);if(cm.z>sau(cm.xy)+1.)e=m;else a=m;}vec3 cm=chieu(p+r*e);float me=smoothstep(0.,.08,min(min(cm.x,1.-cm.x),min(cm.y,1.-cm.y)));return mix(tr,nen(cm.xy,nhamR*7.),me);} }
  if(d>1.5e5&&i>20)kq=mix(nen(c.xy,1.+nhamR*6.),tr,smoothstep(.12,0.,min(c.x,1.-c.x)));
  bt=b;b+=s;s*=1.24;}
 return kq;}
float tia(vec2 q){float x=set_.x+.05*(no(vec2(q.y*7.,set_.y))-.5)+.035*(no(vec2(q.y*23.,set_.y+9.))-.5)+.012*(no(vec2(q.y*70.,set_.y+5.))-.5);float d=abs(q.x-x),s=.0011/(d+.0006)*step(q.y,set_.w);
 float x2=x+(q.y-.12)*(.35*h1(set_.y)-.1)+.03*(no(vec2(q.y*31.,set_.y+2.))-.5);s+=.0005/(abs(q.x-x2)+.0006)*step(.12,q.y)*step(q.y,.34);return s*set_.z;}
void main(){
 float d=sau(uv),m,m2;vec3 N=phap(uv,m),p=viTri(uv,d),V=normalize(p-L);bool tr=d>1.5e5,ng=m>.9,co=abs(m-.333)<.1;float ph=abs(m-.667)<.1?1.:0.;
 vec2 q=uv; // cỏ lá lay theo gió: chỉ xê dịch trong vùng cỏ
 if(co){float s=no(p.xy*.006-huong*wt*1.2)-.35;vec2 o=vec2(s*.7+.3*sin(t*5.+p.x*.03+p.y*.021)*(.3+s),.25*s)*gio*min(3.2/max(d,250.),.008)*vec2(1,-1)*(dot(huong,R.xy)<0.?-1.:1.);vec2 k=uv-o;phap(k,m2);if(abs(m2-.333)<.1&&abs(sau(k)-d)<d*.35)q=k;}
 vec3 c=nen(q,0.);
 if(tr){vec2 k=V.xy/max(V.z+.12,.05);float may=fbm(k*1.3-huong*wt*.02)*.6+fbm(k*3.1-huong*wt*.045)*.4;c*=mix(1.,.55+.95*may,.75*clamp(amu*1.2-.1,0.,1.)*smoothstep(0.,.12,V.z));c+=vec3(.75,.85,1.)*tia(uv);}
 float w=0.;
 if(!tr&&uot+vung>.003){
  float nh=texture(HH,uv).b,h=ho(p),nz=N.z,vet=1.;if(ng)h=max(h,.85); vec2 px1=2.2/vec2(textureSize(PN,0)); vec3 Nm=N; for(int i=0;i<6;i++){float a=float(i)*1.047;float mi;vec3 ni=phap(uv+vec2(cos(a),sin(a))*px1,mi);if(abs(mi-m)<.1)Nm+=ni;} Nm=normalize(Nm); nz=Nm.z; N=normalize(mix(Nm,N,ng?1.:.35));
  if(abs(nz)<.75&&!ng&&!co){float a=dot(p.xy,normalize(vec2(-N.y,N.x)+1e-4));vet=.35+.9*smoothstep(.35,.65,fbm(vec2(a*.022,p.z*.0035)))*smoothstep(.2,.7,no(vec2(a*.12,p.z*.006+t*.12*mua)));}
  w=uot*h*clamp(vet,0.,1.)*(ng?1.:1.)*mix(.55,1.,smoothstep(-.3,.5,nz));
  float da=smoothstep(1.12,1.5,c.r/max(c.b,.001))*(ng?1.:0.); float hap=ng?1.:smoothstep(.12,.6,nh); vec3 cu=c; // vật xốp hút nước nên sẫm và đậm màu hơn
  float g=dot(c,vec3(.3,.6,.1)); c=mix(vec3(g),c,1.+.22*w)*mix(1.,ng?mix(.36,.9,da):.5,w*hap); c=max(c,0.);
  // vũng: chỗ trũng đã có trong vật liệu gốc trước, rồi lan theo nhiễu thế giới
  float cao=fbm(p.xy*.0065)*.62+fbm(p.xy*.03)*.38+(1.-smoothstep(.1,.45,nh))*.35,ng_=mix(.98,.38,sqrt(clamp(vung,0.,1.))); float v=ph*smoothstep(ng_,ng_+.07,cao)*smoothstep(.72,.9,nz+.1)*mix(.3,1.,h)*step(.003,vung); float me=ph*smoothstep(ng_-.12,ng_,cao)*step(.003,vung);
  c*=mix(1.,.72,me*(1.-v)*vung);
  float xa=smoothstep(3500.,400.,d); vec3 Nn=N;
  if(v>.01){vec2 g2=gon(p.xy*.055,mua*h)*.16*xa; vec2 s=vec2(no(p.xy*.05-huong*t*1.5),no(p.xy*.05+9.-huong*t*1.3))-.5; g2+=s*.035*(.2+gio)*xa; Nn=normalize(mix(N,vec3(g2,1),v));}
  else if(w>.05&&nz<.75&&!co)Nn=normalize(N+vec3(no(p.xz*.2+vec2(0,t*3.*mua))-.5,no(p.yz*.2+vec2(3,t*3.*mua))-.5,0)*.12*w);
  vec3 r=reflect(V,Nn);r.z=mix(r.z,abs(r.z),v);float cs=clamp(-dot(V,Nn),0.,1.),fr=.02+.98*pow(1.-cs,5.);
  float ro=mix(mix(.62,.34,w),.03,v); if(ng)ro=.42; if(co)c+=troiTB()*.035*w*(.4+.6*Nm.z)*(1.-v); float k=mix(w*(co?0.:abs(m-.165)<.05?.12:ng?.6:1.)*min(fr*1.25+.02,.42),mix(.30,1.,fr)*.94,v);
  if(k>.004){float nhieu=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));vec3 pc=soi(p+N*(1.+d*.0012),normalize(r+(1.-v)*ro*.10*(h3(gl_FragCoord.xy)-.5)),ro,nhieu);
   pc=mix(pc,troiTB()*.8,(1.-v)*.45); c=mix(c*mix(1.,.42,v),pc,clamp(k,0.,1.));}
  // nắng lóe trên mặt ướt, chỉ ở chỗ ảnh gốc có nắng
  float nang=clamp(dot(cu,vec3(.33))/max(dot(lin(textureLod(N1,uv,2.).rgb),vec3(.33)),.004)-1.,0.,2.)*(1.-amu); vec3 H=normalize(Nang-V); c+=vec3(1.,.8,.55)*nang*pow(max(dot(Nn,H),0.),mix(60.,500.,v))*(w*.35+v*1.6);
  if(ng&&mua>.02){vec2 e=uv*vec2(420.,236.);vec3 z=h3(floor(e)+floor(t*2.+h2(floor(e))*5.));c+=troiTB()*step(z.z,.10*mua)*smoothstep(.2,.05,length(fract(e)-.3-z.xy*.4))*.5*h;}
 }
 // sương và màn mưa xa
 float dd=tr?14000.:d,cao2=p.z-L.z+160.; if(tr)cao2=max(0.,V.z)*14000.;
 float bay=fbm(p.xy*.0011-huong*wt*.09)*.8+.6; if(tr)bay=1.;
 float mu=(suong*1.6*bay*exp(-max(cao2,0.)*mix(.0011,.0004,suong))+mua*.42*exp(-max(cao2,0.)*.00012))*max(dd-250.,0.)*.00026;
 mu+=mua*.12*smoothstep(90.,0.,cao2)*smoothstep(300.,1800.,d)*(tr?0.:1.);
 float goc=atan(V.y,V.x),man=fbm(vec2(goc*9.+V.z*gio*3.-wt*.05,V.z*.9+t*.35))*fbm(vec2(goc*34.+V.z*gio*9.,V.z*1.4+t*1.1))*1.9; mu*=mix(1.,.45+1.1*man,mua*smoothstep(700.,5000.,dd));
 float f=(1.-exp(-mu))*.94; vec3 mau=troiTB()*mix(vec3(.86,.89,.92),vec3(1.),suong)*(1.+.25*suong); if(amu<.6)mau+=vec3(.20,.13,.07)*(1.-amu)*pow(max(dot(V,Nang),0.),6.);
 c=mix(c,mau,f); ra=vec4(pow(max(c,0.),vec3(1./2.2)),1);
}`;
const VS_MUA = CHUNG + `
uniform float pxH; out vec2 e; out float a,z;
void main(){float i=float(gl_InstanceID);vec3 b=h3(vec2(i*.731,i*.117+3.)),b2=h3(vec2(i*.31+9.,i*.53));bool gan=b2.x<.45;vec3 box=gan?vec3(900,900,700):vec3(3000,3000,1500);
 vec3 v=vec3(huong*(60.+gio*820.)*(.85+.3*b2.y),-(820.+280.*b2.z)); vec3 tam=L+F*box.x*.42;
 vec3 p=b*box+vec3(huong*gt*(.85+.3*b2.y),v.z*t);p=mod(p-tam+box*.5,box)+tam-box*.5;
 float dai=mix(.012,.021,b2.y)*(1.+.3*mua);vec3 p2=p-v*dai;vec2 k=vec2(gl_VertexID&1,gl_VertexID>>1);vec3 g=mix(p,p2,k.y),T=normalize(v),S=normalize(cross(T,normalize(g-L)));z=dot(g-L,F);
 float rong=.13+.10*b2.z,mot=max(z,1.)*tanF.y*2./pxH*.85,ro=max(rong,mot);g+=S*(k.x-.5)*2.*ro;
 float s=smoothstep(45.,190.,z)*(rong/ro*.75+.25)*smoothstep(box.x*.95,box.x*.55,z); if(mai(p.xy)>p.z+10.)s*=xop*.55;
 a=s*(gan?.36:.31)*(.6+.8*b.x);e=k*2.-1.;vec3 c=chieu(g);gl_Position=z<10.||a<.004?vec4(9,9,9,1):vec4(c.x*2.-1.,1.-c.y*2.,0,1);}`;
const FS_MUA = CHUNG + `in vec2 e;in float a,z;out vec4 ra;uniform vec2 px;
void main(){vec2 uv=vec2(gl_FragCoord.x,px.y-gl_FragCoord.y)/px;if(sau(uv)<z)discard;float s=a*(1.-e.x*e.x)*(1.-e.y*e.y);vec3 c=pow(troiTB()*1.5+.02+chop*.3,vec3(1./2.2));ra=vec4(min(c,1.)*s,s);}`;
const VS_BAN = CHUNG + `
uniform float pxH; out vec2 e; out float a,k,z,hs;
void main(){float i=float(gl_InstanceID),doi=.2+.12*h1(i*1.7),s=t/doi+h1(i*3.1)*9.;k=fract(s);vec3 b=h3(vec2(i*.37,mod(floor(s),977.)*1.31)),b2=h3(vec2(floor(s)*.7,i*.91));vec2 uv=vec2(b.x,b2.x<.75?mix(.45,1.,pow(b.y,.8)):b.y);
 float d=sau(uv),m;vec3 N=phap(uv,m),p=viTri(uv,d);float ok=step(.45,N.z)*step(d,5000.)*step(b.z,ho(p));if(abs(m-.333)<.1)ok*=step(b2.y,.35);
 float r=(m>.9?2.6:4.8)*(.6+.8*b2.z);r=max(r,d*tanF.y*2./pxH*2.2);vec2 q=vec2(gl_VertexID&1,gl_VertexID>>1);e=vec2(q.x*2.-1.,q.y);hs=b2.z*50.;z=d;a=ok*smoothstep(5000.,900.,d)*.9;
 vec3 g=p+R*e.x*r+U*(q.y*1.7-.35)*r,c=chieu(g);gl_Position=ok<.5?vec4(9,9,9,1):vec4(c.x*2.-1.,1.-c.y*2.,0,1);}`;
const FS_BAN = CHUNG + `in vec2 e;in float a,k,z,hs;out vec4 ra;
void main(){float s=0.;vec2 q=vec2(e.x,e.y*1.7-.35);for(int i=0;i<6;i++){float f=float(i),vx=(h1(hs+f)-.5)*1.7,vy=1.7+1.6*h1(hs+f*3.3);vec2 o=vec2(vx*k,vy*k-3.1*k*k);s+=smoothstep(.12,.02,length((q-o)*vec2(1.2,.8)))*step(-.05,o.y);}
 float rr=length(vec2(q.x,q.y*3.2));s+=smoothstep(.13,0.,abs(rr-k*.85))*.5;s=min(s,1.)*(1.-k)*a;vec3 c=pow(troiTB()*1.25+.015,vec3(1./2.2));ra=vec4(min(c,1.)*s,s);}`;
const FS_CUOI = CHUNG + `in vec2 uv;out vec4 ra;uniform sampler2D A;uniform float chia,ong,tl;
void main(){vec2 q=uv;float bong=0.;
 if(ong>.01){for(int k=0;k<2;k++){float s=k==0?9.:17.;vec2 g=vec2(uv.x*tl,uv.y)*s;float cot=floor(g.x);g.y-=t*(k==0?.05:.0)*(1.+h1(cot));vec2 i=floor(g),f=fract(g)-.5;vec3 h=h3(i+float(k)*71.);float tt=fract(h.z*7.+t*.06),r=.17*h.x*(1.-tt)*step(h.y,ong*.55);vec2 e=f-(h.xy-.5)*.5;float d=length(e*vec2(1.,.85));if(d<r){q-=e*.16*(1.-d/r)/s*6.*smoothstep(r,r*.6,d);bong+=smoothstep(r*.2,r*.9,d)*smoothstep(r,r*.9,d)*.05*e.y/r-.03;}}}
 vec3 c=textureLod(A,vec2(q.x,1.-q.y),0.).rgb*(1.-bong);if(uv.x<chia)c=texture(N0,uv).rgb;ra=vec4(c,1);}`;

export const KIEU = {
  goc:   {ten:'Hiện tại',       ta:'Cảnh như trong game lúc này, không thêm gì.',                               mua:0,   gio:.15,uot:0,  vung:0,  suong:0,  amu:0,  toi:0,  set:0, ong:0},
  phun:  {ten:'Mưa phùn',       ta:'Hạt nhỏ và thưa, đá bắt đầu sẫm lại, vài vũng nông.',                       mua:.22, gio:.12,uot:.5, vung:.22,suong:.28,amu:.75,toi:0,  set:0, ong:0},
  dam:   {ten:'Mưa dầm',        ta:'Theo hướng The Witcher 3: mưa đều, đường bùn đọng nước, trời xám thấp.',    mua:.62, gio:.3, uot:.9, vung:.6, suong:.22,amu:1,  toi:.08,set:0, ong:0},
  bao:   {ten:'Bão',            ta:'Theo hướng ELDEN RING: mưa xiên theo gió giật, cỏ rạp, chớp soi cả thành.', mua:1,   gio:.95,uot:1,  vung:.72,suong:.2, amu:1,  toi:.3, set:.7,ong:0},
  suong: {ten:'Sương mù',       ta:'Không mưa, sương dày trôi sát đất, bề mặt còn ẩm.',                          mua:0,   gio:.12,uot:.42,vung:.2, suong:1,  amu:.85,toi:0,  set:0, ong:0},
  tanh:  {ten:'Tạnh mưa',       ta:'Nắng trở lại trên mặt đất còn ướt, vũng nước phẳng soi trời.',                mua:0,   gio:.2, uot:.85,vung:.68,suong:.12,amu:.08,toi:0,  set:0, ong:0},
};
export const THANH = {mua:'Lượng mưa',gio:'Sức gió',uot:'Độ ướt',vung:'Vũng nước',suong:'Sương',amu:'Trời âm u',toi:'Tối thêm',set:'Sấm chớp',ong:'Giọt trên ống kính'};
// giây để đi hết quãng: mưa tới nhanh, đất ướt chậm hơn, khô chậm nhất
const TOC = {mua:[3,3],gio:[4,4],uot:[7,14],vung:[12,18],suong:[6,6],amu:[5,5],toi:[5,5],set:[2,1],ong:[4,3]};

const CHU_KY_SET = 10; // giây giữa hai lần sét; thanh Sấm chớp chỉ đổi độ mạnh

export class ThoiTiet {
  constructor(cv) {
    const gl = this.gl = cv.getContext('webgl2', {alpha:false, antialias:false, powerPreference:'high-performance', preserveDrawingBuffer:true});
    if (!gl) throw new Error('Trình duyệt này không có WebGL2.');
    this.cv = cv; this.dich = {...KIEU.goc}; this.gt = {...KIEU.goc}; this.t = 40; this.gio_ = 0; this.troi_ = 40; this.giat = .15; this.chia = 0; this.chop = 0; this.tia = [.7,1,0,.5]; this.hen = 3; this.nhay = []; this.tl = 1; this.fps = 60; this.kho = {}; this.nhanh = 1; this.khiSet = null;
    const P = (v,f) => { const p = gl.createProgram(); for (const [k,s] of [[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]) { const o = gl.createShader(k); gl.shaderSource(o,s); gl.compileShader(o); if (!gl.getShaderParameter(o,gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); gl.attachShader(p,o); }
      gl.linkProgram(p); if (!gl.getProgramParameter(p,gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p)); const u = {}; for (let i = 0; i < gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS); i++) { const n = gl.getActiveUniform(p,i).name; u[n] = gl.getUniformLocation(p,n); } return {p,u}; };
    this.P = {canh:P(VS_FULL,FS_CANH), mua:P(VS_MUA,FS_MUA), ban:P(VS_BAN,FS_BAN), cuoi:P(VS_FULL,FS_CUOI)};
    gl.bindVertexArray(gl.createVertexArray()); this.A = gl.createTexture(); this.fb = gl.createFramebuffer();
  }
  async anh(u, dl) {
    const r = await fetch(u); if (!r.ok) throw new Error('Thiếu ' + u); const b = await createImageBitmap(await r.blob(), {colorSpaceConversion:'none', premultiplyAlpha:'none'}), gl = this.gl, x = gl.createTexture();
    gl.bindTexture(gl.TEXTURE_2D, x); gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,b); b.close();
    const n = dl ? gl.NEAREST : gl.LINEAR; gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,n); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,dl ? n : gl.LINEAR_MIPMAP_LINEAR); if (!dl) gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE); return x;
  }
  async moCanh(ma, xop) {
    if (!this.kho[ma]) { const d = 'du_lieu/' + ma; const [cam,...x] = await Promise.all([fetch(d+'.json').then(r => r.json()), this.anh(d+'_nang.jpg'), this.anh(d+'_u.jpg'), this.anh(d+'_chop.jpg'), this.anh(d+'_hh.png',1), this.anh(d+'_pn.png',1), this.anh(d+'_tren.png',1)]);
      const p = cam.pitch*Math.PI/180, y = cam.yaw*Math.PI/180, a = cam.tren.rong*.42, th = Math.tan(cam.fov*Math.PI/360);
      this.kho[ma] = {x, xop, cam, L:cam.vt, F:[Math.cos(p)*Math.cos(y),Math.cos(p)*Math.sin(y),Math.sin(p)], R:[-Math.sin(y),Math.cos(y),0], U:[-Math.sin(p)*Math.cos(y),-Math.sin(p)*Math.sin(y),Math.cos(p)], TC:[cam.vt[0]+Math.cos(y)*a,cam.vt[1]+Math.sin(y)*a,0], tanF:[th,th*cam.cao/cam.rong]}; }
    this.C = this.kho[ma];
  }
  dat(k, ngay) { this.dich = {...this.dich, ...k}; if (ngay) this.gt = {...this.dich}; }
  coKhung(w, h) { const gl = this.gl; if (this.w == w && this.h == h) return; this.w = w; this.h = h; gl.bindTexture(gl.TEXTURE_2D,this.A); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,null); for (const k of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D,k,gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
    gl.bindFramebuffer(gl.FRAMEBUFFER,this.fb); gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,this.A,0); }
  set(manh = 1) { this.nhay = [[0,.55*manh],[.09,.12],[.15,1*manh],[.42,.3*manh]].map(([a,b]) => [this.t+a,b]); this.tia = [.12+.76*Math.random(), Math.random()*90, 0, .3+.25*Math.random()]; this.khiSet?.(manh); }
  buoc(dt) {
    this.t += dt; for (const k in TOC) { const d = this.dich[k]-this.gt[k], v = dt/TOC[k][d > 0 ? 0 : 1]*this.nhanh; this.gt[k] += Math.abs(d) <= v ? d : Math.sign(d)*v; }
    if (this.gt.set > .02 && (this.hen -= dt) < 0) { this.hen += CHU_KY_SET; this.set(.45+.55*this.gt.set); }
    this.giat = this.gt.gio*(1+.3*Math.sin(this.t*.9)*Math.sin(this.t*.37)); this.gio_ += (60+820*this.giat)*dt; this.troi_ += (1+1.5*this.giat)*dt;
    let c = 0; for (const [a,b] of this.nhay) if (this.t >= a) c = Math.max(c, b*Math.exp(-(this.t-a)*9)); this.chop = c < .004 ? 0 : c; this.tia[2] = c > .1 ? c*1.4 : 0;
  }
  dung(P, w, h) {
    const gl = this.gl, {p,u} = P, C = this.C, g = this.gt, f = (n,...v) => u[n] && gl['uniform'+v.length+'f'](u[n],...v); gl.useProgram(p);
    ['N0','N1','N2','HH','PN','TR'].forEach((n,i) => { gl.activeTexture(gl.TEXTURE0+i); gl.bindTexture(gl.TEXTURE_2D,C.x[i]); u[n] && gl.uniform1i(u[n],i); });
    f('L',...C.L); f('F',...C.F); f('R',...C.R); f('U',...C.U); f('TC',...C.TC); f('sky0',...C.cam.troi.nang); f('sky1',...C.cam.troi.u); f('sky2',...C.cam.troi.chop); f('Nang',...C.cam.nang); f('tanF',...C.tanF); f('trRong',C.cam.tren.rong); f('trZ',C.cam.tren.z); f('xop',C.xop); f('t',this.t); f('gt',this.gio_); f('wt',this.troi_);
    for (const k of ['mua','uot','vung','suong','amu','toi']) f(k,g[k]); f('gio',this.giat); f('chop',this.chop); f('set_',...this.tia); const a = C.R; f('huong',a[0]*.94+C.F[0]*.34,a[1]*.94+C.F[1]*.34); f('px',w,h); f('pxH',h); return f;
  }
  ve() {
    const gl = this.gl; if (!this.C) return; const W = this.cv.width, H = this.cv.height, w = Math.round(W*this.tl), h = Math.round(H*this.tl), g = this.gt; this.coKhung(w,h);
    gl.bindFramebuffer(gl.FRAMEBUFFER,this.fb); gl.viewport(0,0,w,h); gl.disable(gl.BLEND); this.dung(this.P.canh,w,h); gl.drawArrays(gl.TRIANGLES,0,3);
    if (g.mua > .005) { gl.enable(gl.BLEND); gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA); this.dung(this.P.ban,w,h); gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,Math.round(5200*g.mua)); this.dung(this.P.mua,w,h); gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,Math.round(26000*g.mua)); gl.disable(gl.BLEND); }
    gl.bindFramebuffer(gl.FRAMEBUFFER,null); gl.viewport(0,0,W,H); const f = this.dung(this.P.cuoi,W,H); gl.activeTexture(gl.TEXTURE6); gl.bindTexture(gl.TEXTURE_2D,this.A); gl.uniform1i(this.P.cuoi.u.A,6); f('chia',this.chia); f('ong',g.ong); f('tl',W/H); gl.drawArrays(gl.TRIANGLES,0,3);
  }
}

// Tiếng mưa, gió, sấm tổng hợp tại chỗ, không dùng tệp âm thanh
export class Tieng {
  constructor() { const c = this.c = new AudioContext(), n = c.sampleRate*4, b = this.b = c.createBuffer(1,n,c.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = Math.random()*2-1; this.ra = c.createGain(); this.ra.connect(c.destination); this.ra.gain.value = .5;
    const lop = (k,f,q) => { const s = c.createBufferSource(), l = c.createBiquadFilter(), g = c.createGain(); s.buffer = b; s.loop = true; l.type = k; l.frequency.value = f; l.Q.value = q; g.gain.value = 0; s.connect(l).connect(g).connect(this.ra); s.start(Math.random()*0); return {g:g.gain,f:l.frequency}; };
    this.xi = lop('highpass',2600,.4); this.ram = lop('bandpass',620,.5); this.gio = lop('bandpass',260,1.6); }
  dat(g, t) { const c = this.c.currentTime, s = (p,v) => p.setTargetAtTime(v,c,.2); s(this.xi.g,.16*g.mua); s(this.ram.g,.30*g.mua*g.mua); s(this.gio.g,.5*g.gio*g.gio*(.6+.4*Math.sin(t*.9))); s(this.gio.f,220+160*g.gio*(1+Math.sin(t*.6))); }
  sam(m) { const c = this.c, t = c.currentTime+.6+Math.random()*1.4, s = c.createBufferSource(), l = c.createBiquadFilter(), g = c.createGain(); s.buffer = this.b; s.loop = true; l.type = 'lowpass'; l.frequency.setValueAtTime(420,t); l.frequency.exponentialRampToValueAtTime(60,t+3.5); g.gain.setValueAtTime(0,t); g.gain.linearRampToValueAtTime(1.6*m,t+.05); g.gain.exponentialRampToValueAtTime(.35*m,t+.7); g.gain.linearRampToValueAtTime(.6*m,t+1.1); g.gain.exponentialRampToValueAtTime(.001,t+4.5); s.connect(l).connect(g).connect(this.ra); s.start(t); s.stop(t+4.6); }
}
