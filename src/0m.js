"use strict";{
const $=s=>document.querySelector(s),T=THREE,PI=Math.PI;
const rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a),pick=a=>a[Math.random()*a.length|0],clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),lerp=(a,b,t)=>a+(b-a)*t;
const hash=(a,b=0)=>{let h=Math.sin(a*127.1+b*311.7)*43758.5453;return h-Math.floor(h)};
/* 画質 0軽い 1標準 2高い */
const QK='yururi-q';let QL=matchMedia('(pointer:coarse)').matches?1:2;try{const q=localStorage.getItem(QK);if(q!==null)QL=clamp(+q||0,0,2)}catch(e){}
const SG=n=>Math.max(5,Math.round(n*[.8,1.2,1.7][QL]));
/* ---------- 質感つきの材質 ---------- */
const MT={plain:0,wood:1,metal:2,leaf:3,gloss:4,cloth:5,skin:6,stone:7,tile:8,brick:9,hair:10,scale:11,snow:12,glass:13,straw:14,plaster:15,bark:17};
/* 写真から取り出した、こまかい凹凸と濃淡（Poly Haven, CC0） */
const GL2=(()=>{try{return!!document.createElement('canvas').getContext('webgl2')}catch(e){return false}})(),DN=7,tex0=(()=>{const t=new T.DataTexture2DArray(new Uint8Array([127,127,127,255]),1,1,1);t.format=T.RGBAFormat;t.needsUpdate=true;return t})(),PH={};
const imgL=u=>new Promise((y,n)=>{const i=new Image();i.onload=()=>y(i);i.onerror=n;i.src=u});
async function loadTex(){if(!QL||!GL2||PH.grass)return;try{const[d,...g]=await Promise.all(['detail','grass','path','sand','soil'].map(k=>imgL('tex/'+k+'.jpg')));const c=document.createElement('canvas'),s=QL>1?512:256;c.width=s;c.height=s*DN;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(d,0,0,s,s*DN);const t=new T.DataTexture2DArray(new Uint8Array(x.getImageData(0,0,s,s*DN).data.buffer),s,s,DN);t.format=T.RGBAFormat;t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.anisotropy=4;t.needsUpdate=true;['grass','path','sand','soil'].forEach((k,i)=>PH[k]=g[i]);U.uX.value=t;U.uXk.value=1}catch(e){}}
const U={uX:{value:tex0},uXk:{value:0},uT:{value:0},uN:{value:0},uO:{value:0},uL:{value:Array.from({length:8},()=>new T.Vector4(0,-99,0,0))}};
const NOISE=`float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
vec3 bmp(vec3 N,float h){vec3 a=dFdx(-vViewPosition),b=dFdy(-vViewPosition),r=cross(b,N),s=cross(N,a);float d=dot(a,r);return normalize(abs(d)*N-sign(d)*(dFdx(h)*r+dFdy(h)*s));}`;
const matV=new T.MeshStandardMaterial({vertexColors:true,roughness:.9,metalness:0,side:T.DoubleSide,envMapIntensity:.5});
matV.onBeforeCompile=s=>{Object.assign(s.uniforms,U);
 s.vertexShader='attribute float mt;attribute vec3 lp;varying float vMt;varying vec3 vLp,vWp;uniform float uT;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
 vMt=mt;vLp=lp;
 #ifdef USE_INSTANCING
 mat4 wM=modelMatrix*instanceMatrix;
 #else
 mat4 wM=modelMatrix;
 #endif
 vWp=(wM*vec4(transformed,1.)).xyz;
 if(mt>2.5&&mt<3.5){float k=smoothstep(.02,2.2,vWp.y)*.5+.12*step(vWp.y,1.)*lp.y;transformed+=vec3(sin(uT*1.6+vWp.x*.9+vWp.z*.7),.3*sin(uT*2.3+vWp.x*2.),cos(uT*1.3+vWp.z))*k*.05;}`).replace('#include <skinning_vertex>','#include <skinning_vertex>\n#ifdef USE_SKINNING\nvWp=(wM*vec4(transformed,1.)).xyz;\n#endif');
 s.fragmentShader='varying float vMt;varying vec3 vLp,vWp;uniform float uN,uT,uO,uXk;uniform vec4 uL[8];uniform highp sampler2DArray uX;\n'+s.fragmentShader.replace('#include <clipping_planes_pars_fragment>','#include <clipping_planes_pars_fragment>\n'+NOISE).replace('#include <color_fragment>',`#include <color_fragment>

 vec3 px=vec3(.5);{int kd=int(vMt+.5);float ly=0.,on=0.,sc=1.;if(kd==1){ly=0.;sc=.9;}else if(kd==7||kd==9){ly=1.;sc=.8;}else if(kd==8){ly=2.;sc=1.3;}else if(kd==15){ly=3.;sc=.7;}else if(kd==5){ly=4.;sc=2.6;}else if(kd==14){ly=5.;sc=1.1;}else if(kd==17){ly=6.;sc=1.1;}
 vec3 Q=vLp*sc,nq=abs(cross(dFdx(vLp),dFdy(vLp)));nq=pow(nq/max(.0000001,max(nq.x,max(nq.y,nq.z))),vec3(5.));nq/=nq.x+nq.y+nq.z;
 vec3 a=texture(uX,vec3(Q.zy,ly)).rgb,b=texture(uX,vec3(Q.xz,ly)).rgb,c=texture(uX,vec3(Q.xy,ly)).rgb;if(kd==1||kd==5||kd==7||kd==8||kd==9||kd==14||kd==15||kd==17)px=mix(px,a*nq.x+b*nq.y+c*nq.z,uXk);}
 int mi=int(vMt+.5);if(mi==17)mi=1;float rg=.92,me=0.,hh=0.;vec3 q=vLp;float big=ns(vWp*1.7);vec3 dc=diffuseColor.rgb;
 if(mi==1){vec3 w=q*vec3(3.,3.,3.);float lo=abs(q.x)+abs(q.z);float g=ns(vec3(q.x*26.,q.y*5.,q.z*26.))*.6+ns(vec3(q.x*5.,q.y*30.,q.z*5.))*.4;g+=.5*ns(w*2.);dc*=.74+.4*g;hh=g*.006;rg=.72;}
 else if(mi==2){rg=.32+.2*ns(q*14.);me=.75;dc*=.92+.16*big;}
 else if(mi==3){dc*=.8+.42*ns(vWp*5.);rg=.75;}
 else if(mi==4){rg=.24;}
 else if(mi==5){float we=sin(q.x*190.+q.z*190.)*sin(q.y*190.);float fo=ns(q*7.);dc*=.9+.2*fo+.03*we;hh=fo*.016;rg=1.;}
 else if(mi==6){rg=.58;dc*=.97+.06*ns(q*9.);}
 else if(mi==7){float g=ns(q*9.)*.6+ns(q*31.)*.4;dc*=.72+.5*g;hh=g*.02;rg=.95;}
 else if(mi==8){float g=ns(q*13.);dc*=.82+.32*g;hh=g*.006;rg=.66;}
 else if(mi==9){vec2 b=vec2((q.x+q.z)*3.6,q.y*7.6);b.x+=.5*mod(floor(b.y),2.);vec2 f=fract(b);float e=min(min(f.x,1.-f.x)*2.1,min(f.y,1.-f.y));float mo=smoothstep(.05,.13,e);float v=h3(vec3(floor(b),3.));dc=mix(vec3(.62,.57,.5),dc*(.7+.55*v),mo);dc*=.85+.3*ns(q*17.);hh=mo*.014;rg=.95;}
 else if(mi==10){float g=ns(vec3(q.x*46.,q.y*7.,q.z*46.));dc*=.76+.46*g;hh=g*.006;rg=.46;}
 else if(mi==11){vec2 b=vec2(q.x*17.,q.y*17.);b.x+=.5*mod(floor(b.y),2.);vec2 f=fract(b)-.5;float e=length(f+vec2(.22,0.));dc*=.86+.26*smoothstep(.62,.3,e);rg=.26;me=.12;hh=-e*.005;}
 else if(mi==12){dc*=.95+.08*ns(q*6.);rg=.8-.35*step(.93,h3(floor(vWp*38.)));hh=ns(q*5.)*.03;}
 else if(mi==16){rg=.8;}
 else if(mi==13){rg=.06;me=.1;dc=mix(vec3(.12,.24,.29)+.12*big,dc*.5,uN);}
 else if(mi==14){float g=ns(vec3(q.x*38.,q.y*38.,q.z*6.))*.5+ns(vec3(q.x*6.,q.y*44.,q.z*38.))*.5;dc*=.62+.72*g;hh=g*.014;rg=1.;}
 else if(mi==15){float g=ns(q*5.)*.5+ns(q*23.)*.5;dc*=.88+.2*g;hh=g*.008;rg=.95;}
 else{dc*=.94+.1*ns(q*11.);}
 if(uXk>.5){vec3 e=px-.5;int kd=int(vMt+.5);float ka=kd==17?1.15:kd==1?.7:kd==5?.42:kd==15?.4:kd==14?.8:.75,kh=kd==17?.05:kd==7||kd==9?.035:kd==14?.03:kd==5?.006:.012;dc*=max(.2,1.+e.r*ka);hh+=e.g*kh;rg=clamp(rg+e.b*.45,.05,1.);}
 dc*=mix(.66,1.,smoothstep(-.02,.42,vWp.y));
 diffuseColor.rgb=dc;diffuseColor.rgb*=1.-.26*uO*(1.-uN)*smoothstep(.5,.7,ns(vec3(vWp.x*.085+uT*.035,3.,vWp.z*.085-uT*.02)));`).replace('#include <roughnessmap_fragment>','float roughnessFactor=rg;').replace('#include <metalnessmap_fragment>','float metalnessFactor=me;').replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\n if(mi==3||mi==16)normal*=gl_FrontFacing?1.:-1.;\n if(hh!=0.)normal=bmp(normal,hh);').replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
 {float fr=pow(1.-abs(dot(normalize(vViewPosition),normal)),3.);
 if(mi==13)totalEmissiveRadiance+=vec3(1.,.62,.24)*uN*(.75+.35*ns(vWp*vec3(2.,3.,2.)));
 else if(mi==5||mi==6||mi==10)totalEmissiveRadiance+=dc*fr*.35*(1.-.6*uN);
 else if(mi==3)totalEmissiveRadiance+=dc*vec3(.55,.6,.2)*.16*(1.-uN);vec3 wN=inverseTransformDirection(normal,viewMatrix);float lq=0.;for(int i=0;i<8;i++){vec3 lv=uL[i].xyz-vWp;float ld=length(lv);lq+=uL[i].w*(.3+.7*max(dot(wN,lv/ld),0.))*pow(clamp(1.-ld/4.6,0.,1.),2.);}totalEmissiveRadiance+=dc*vec3(1.5,.82,.36)*min(lq,1.6)*uN;}`);if(!GL2)s.fragmentShader=s.fragmentShader.replace('uniform highp sampler2DArray uX;','').replace(/\n vec3 a=texture\(uX[^\n]*/,'}')};
const groundMat=t=>{const m=new T.MeshStandardMaterial({map:t,roughness:.95,envMapIntensity:.4});m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);s.vertexShader='varying vec3 vWp;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvWp=(modelMatrix*vec4(transformed,1.)).xyz;');s.fragmentShader='varying vec3 vWp;uniform float uN,uT,uO,uXk;uniform vec4 uL[8];\n'+s.fragmentShader.replace('#include <clipping_planes_pars_fragment>','#include <clipping_planes_pars_fragment>\n'+NOISE).replace('#include <color_fragment>',`#include <color_fragment>
 float g1=ns(vWp*vec3(7.,1.,7.)),g2=ns(vWp*vec3(23.,1.,23.));diffuseColor.rgb*=.9+.12*g1+.08*g2;float hh=g1*.018+g2*.01+dot(diffuseColor.rgb,vec3(.33))*.05*uXk;vec3 dc=diffuseColor.rgb;diffuseColor.rgb*=1.-.26*uO*(1.-uN)*smoothstep(.5,.7,ns(vec3(vWp.x*.085+uT*.035,3.,vWp.z*.085-uT*.02)));`).replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\nnormal=bmp(normal,hh);').replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
 {vec3 wN=inverseTransformDirection(normal,viewMatrix);float lq=0.;for(int i=0;i<8;i++){vec3 lv=uL[i].xyz-vWp;float ld=length(lv);lq+=uL[i].w*(.3+.7*max(dot(wN,lv/ld),0.))*pow(clamp(1.-ld/4.6,0.,1.),2.);}totalEmissiveRadiance+=dc*vec3(1.5,.82,.36)*min(lq,1.6)*uN;}`)};return m};
const matWin=new T.MeshBasicMaterial({vertexColors:true}),matLit=new T.MeshBasicMaterial({vertexColors:true});
/* 空の映りこみ */
function envOf(r){const s=new T.Scene(),g=new T.SphereGeometry(10,24,16),c=[],P=g.attributes.position,a=new T.Color('#5c7d55').convertSRGBToLinear(),h=new T.Color('#f7e9cf').convertSRGBToLinear(),t=new T.Color('#7fbfe6').convertSRGBToLinear();for(let i=0;i<P.count;i++){const y=P.getY(i)/10,k=new T.Color();y<0?k.copy(h).lerp(a,Math.min(1,-y*2.5)):k.copy(h).lerp(t,Math.min(1,y*1.6));c.push(k.r,k.g,k.b)}g.setAttribute('color',new T.Float32BufferAttribute(c,3));s.add(new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,side:T.BackSide})));const l=new T.Mesh(new T.SphereGeometry(1.6,12,8),new T.MeshBasicMaterial({color:new T.Color(9,8,6.5)}));l.position.set(-4,7,4.5);s.add(l);const p=new T.PMREMGenerator(r),e=p.fromScene(s,.03).texture;return e}
/* 色から素材を推しはかる */
const CM={};const reg=(m,a)=>a.split(' ').forEach(c=>CM['#'+c]=MT[m]);
reg('wood','a96d3f 7d5338 d9a86a 8a5a38 5a3722 85583a 75503a 6b4426 8a4a2c 5f3d25 6d4b36 8a6a4c 7d5a3c 7a4426 5a2a1c 7a5238 6f4226 a96d40 8a5b3b 4a3122 c8a06a c99a5e 9b7048');
reg('metal','34525a e2b23c c9d0d2 aab3b5 e0b04a 394043 2c3032 333c40 cfd6d8 e5b93f e6b83c 8a999c a9bcc0 ccc ddd c8ced0 4a5a50 2a3a3e f5c93d');
reg('stone','a59d8c 8d8577 b5ab97 bdb5a3 a0917b b7ae9c c9d2d4 8e9a9d a7b1b3 79868a e9e3d6 c9c3b2');
reg('cloth','4f8fa8 3f8c95 357a83 4fa3ab c4503e d9614c 8c2233 a82d40 2f7d8c fbf6ea f6f0dc f4efe0 8c2440');
reg('leaf','3f8a55 57a365 5d9e4e 6aa84a 6aa352 5f9a4c 5a9a4c 5a9a4d');
reg('straw','e2bd58 c99a3a b98a38 d8b06a');
reg('gloss','23242d 1e1f26 2d2f3b d8392f c9cf55 f3933a f2952e b12c36 c8452f d9774f a4dce2 78a6a0');
/* ---------- 形をまとめて1つのメッシュにする ---------- */
const GC={};const geo=(k,f)=>GC[k]||(GC[k]=f());
const CC={};const col=c=>CC[c]||(CC[c]=new T.Color(c).convertSRGBToLinear());
const mesh3=(v,f)=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setIndex(f);g.computeVertexNormals();return g};
const prismG=()=>{const g=new T.BufferGeometry(),a=.5,v=[[-a,0,a],[a,0,a],[0,1,a],[a,0,-a],[-a,0,-a],[0,1,-a],[a,0,a],[a,0,-a],[0,1,-a],[a,0,a],[0,1,-a],[0,1,a],[-a,0,-a],[-a,0,a],[0,1,a],[-a,0,-a],[0,1,a],[0,1,-a]];g.setAttribute('position',new T.Float32BufferAttribute(v.flat(),3));g.computeVertexNormals();return g};
/* 角を丸めた箱 */
function rbox(w,h,d,r,n){const g=new T.BoxGeometry(1,1,1,n*2+1,n*2+1,n*2+1),P=g.attributes.position,N=g.attributes.normal,H=[w/2,h/2,d/2],m=n*2+1,f=(v,H)=>{const i=Math.round((v+.5)*m);if(i<=n)return[-H+r,-(1-i/n)];return[H-r,(i-n-1)/n]};for(let i=0;i<P.count;i++){const a=[P.getX(i),P.getY(i),P.getZ(i)].map((v,k)=>f(v,H[k])),u=a.map(q=>Math.tan(q[1]*PI/4)),l=Math.hypot(...u)||1,k=u.map(q=>q/l);P.setXYZ(i,a[0][0]+k[0]*r,a[1][0]+k[1]*r,a[2][0]+k[2]*r);N.setXYZ(i,...k)}return g}
function lathe(pr,s){const v=[],n=[],f=[],L=pr.length;for(let i=0;i<L;i++){const a=pr[Math.max(0,i-1)],b=pr[Math.min(L-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1;for(let j=0;j<=s;j++){const t=j/s*PI*2,S=Math.sin(t),C=Math.cos(t);v.push(S*pr[i][0],pr[i][1],C*pr[i][0]);n.push(S*dy/l,-dx/l,C*dy/l)}}for(let i=0;i<L-1;i++)for(let j=0;j<s;j++){const a=i*(s+1)+j,b=a+s+1;f.push(a,a+1,b,b,a+1,b+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setAttribute('normal',new T.Float32BufferAttribute(n,3));g.setIndex(f);return g}
const smoothP=p=>{if(!QL||p.length<3)return p;const o=[],k=QL>1?5:3;for(let i=0;i<p.length-1;i++){const a=p[Math.max(0,i-1)],b=p[i],c=p[i+1],d=p[Math.min(p.length-1,i+2)];const L=Math.hypot(c[0]-b[0],c[1]-b[1]),m=(u,v,w)=>{const q=Math.hypot(w[0]-u[0],w[1]-u[1])||1,t=Math.min(L,Math.hypot(v[0]-u[0],v[1]-u[1])||L,Math.hypot(w[0]-v[0],w[1]-v[1])||L)*.9;return[(w[0]-u[0])/q*t,(w[1]-u[1])/q*t]},A=m(a,b,c),B=m(b,c,d);for(let j=0;j<k;j++){const t=j/k,t2=t*t,t3=t2*t,h=[2*t3-3*t2+1,t3-2*t2+t,-2*t3+3*t2,t3-t2];o.push([0,1].map(n=>{const v=h[0]*b[n]+h[1]*A[n]+h[2]*c[n]+h[3]*B[n];return n?v:Math.max(0,v)}))}}o.push(p[p.length-1]);return o};
/* つぎ目のない、ゆがんだ丸 */
const blob=(k,seg,rough)=>{const R0=Math.round(seg*.6),v=[0,1,0],f=[],nz=(x,y,z)=>1+.1*Math.sin(x*3.7+k)*Math.cos(y*3.1-k*1.3)+.07*Math.sin(z*5.3+k*2+x*2)+rough*(.06*Math.sin(x*9+k*5+y*4)*Math.cos(z*8-k)+.03*Math.sin(y*17+x*11+k)*Math.sin(z*15+k*3));for(let r=1;r<R0;r++)for(let j=0;j<seg;j++){const t=r/R0*PI,a=j/seg*PI*2,x=Math.sin(t)*Math.sin(a),y=Math.cos(t),z=Math.sin(t)*Math.cos(a),q=nz(x,y,z);v.push(x*q,y*q,z*q)}const e=v.length/3;v.push(0,-1,0);for(let j=0;j<seg;j++){f.push(0,1+j,1+(j+1)%seg);f.push(e,e-seg+(j+1)%seg,e-seg+j)}for(let r=0;r<R0-2;r++)for(let j=0;j<seg;j++){const a=1+r*seg+j,b=1+r*seg+(j+1)%seg;f.push(a,a+seg,b,b,a+seg,b+seg)}return mesh3(v,f)};
const cylP=(a,b,h,e)=>[[0,0],[b-e,0],[b,e],[lerp(b,a,.5),h/2],[a,h-e],[a-e,h],[0,h]];
const _v=new T.Vector3(),_m=new T.Matrix4(),_q=new T.Quaternion(),_e=new T.Euler(),_n=new T.Matrix3(),_s=new T.Vector3(),ONE=[1,1,1];
class B{
 constructor(){this.ch={v:[],w:[],l:[]};this.M=new T.Matrix4();this.k='v';this.m=null}
 at(x,y,z,ry,f,s=1){const o=this.M.clone();this.M.multiply(_m.compose(_v.set(x,y,z),_q.setFromEuler(_e.set(0,ry||0,0)),_s.set(s,s,s)));f(this);this.M.copy(o);return this}
 as(m,f){const o=this.m;this.m=MT[m];f(this);this.m=o;return this}
 put(g,c,x=0,y=0,z=0,sx=1,sy=1,sz=1,rx=0,ry=0,rz=0){const m=_m.compose(_v.set(x,y,z),_q.setFromEuler(_e.set(rx,ry,rz)),_s.set(sx,sy,sz));m.premultiply(this.M);_n.getNormalMatrix(m);const E=m.elements,F=_n.elements,P=g.attributes.position.array,N=g.attributes.normal.array,I=g.index&&g.index.array,n=I?I.length:P.length/3,fn=typeof c=='function',C=fn?null:col(c),mt=this.k=='w'&&this.glass?13:this.m??(fn?0:CM[c]??0),p=new Float32Array(n*3),q=new Float32Array(n*3),cc=new Float32Array(n*3),l=new Float32Array(n*3),t=new Float32Array(n).fill(mt);
  for(let i=0;i<n;i++){const k=(I?I[i]:i)*3,X=P[k],Y=P[k+1],Z=P[k+2],a=N[k],b=N[k+1],d=N[k+2],j=i*3;p[j]=E[0]*X+E[4]*Y+E[8]*Z+E[12];p[j+1]=E[1]*X+E[5]*Y+E[9]*Z+E[13];p[j+2]=E[2]*X+E[6]*Y+E[10]*Z+E[14];let u=F[0]*a+F[3]*b+F[6]*d,v=F[1]*a+F[4]*b+F[7]*d,w=F[2]*a+F[5]*b+F[8]*d;const L=Math.hypot(u,v,w)||1;q[j]=u/L;q[j+1]=v/L;q[j+2]=w/L;l[j]=X*sx+x*.37;l[j+1]=Y*sy+y*.37;l[j+2]=Z*sz+z*.37;const K=C||col(c(X*sx,Y*sy,Z*sz));cc[j]=K.r;cc[j+1]=K.g;cc[j+2]=K.b}
  this.ch[this.k=='w'&&this.glass?'v':this.k].push([p,q,cc,l,t]);return this}
 win(f){this.k='w';this.glass=typeof W!='undefined'&&W&&!W.room;f(this);this.k='v';return this} lit(f){this.k='l';f(this);this.k='v';return this}
 box(c,x,y,z,w,h,d,ry=0,rx=0,rz=0,r){const s=Math.min(w,h,d),cl=(this.m??CM[c])==5;if(s<.045&&!r||w>7||d>7)return this.put(geo('b',()=>new T.BoxGeometry(1,1,1)),c,x,y+h/2,z,w,h,d,rx,ry,rz);r=r||Math.min(cl?.09:.035,s*(cl?.42:.24));const n=r>.05?[2,3,5][QL]:QL>1&&s>.3?2:1;return this.put(geo('B'+[w,h,d,r].map(q=>q.toFixed(3)),()=>rbox(w,h,d,r,n)),c,x,y+h/2,z,1,1,1,rx,ry,rz)}
 soft(c,x,y,z,w,h,d,ry=0,rx=0,rz=0){return this.as('cloth',b=>b.box(c,x,y,z,w,h,d,ry,rx,rz,Math.min(w,h,d)*.46))}
 cyl(c,x,y,z,rt,rb,h,s=12,rx=0,rz=0){const R=Math.max(rt,rb);if(R<.032||h<.03)return this.put(geo('c'+(rt/rb).toFixed(2)+'_'+s,()=>new T.CylinderGeometry(rt/rb,1,1,s)),c,x,y+h/2,z,rb,h,rb,rx,0,rz);s=SG(R<.09?9:R<.3?18:R<.8?28:40);const e=Math.min(.03,R*.16,h*.3);return this.put(geo('C'+[rt,rb,h].map(q=>q.toFixed(3)),()=>{const g=lathe(cylP(rt,rb,h,e),s);g.translate(0,-h/2,0);return g}),c,x,y+h/2,z,1,1,1,rx,0,rz)}
 cone(c,x,y,z,r,h,s=12,rx=0,rz=0){return this.put(geo('k'+s,()=>new T.ConeGeometry(1,1,s,1)),c,x,y+h/2,z,r,h,r,rx,0,rz)}
 ball(c,x,y,z,r,sy=1,sz=1,sx=1){const a=(r<.03?[7,5]:r<.07?[9,7]:r<.16?[14,10]:r<.35?[22,16]:[32,22]).map((v,i)=>r<.03?v:SG(v));return this.put(geo('s'+a[0],()=>new T.SphereGeometry(1,...a)),c,x,y,z,r*sx,r*sy,r*sz)}
 ico(c,x,y,z,r,sy=1,ry=0){const k=Math.round(ry*3)%5,st=this.m==7,g=SG(r<.08?7:r<.2?12:r<.4?18:24);return this.put(geo('bl'+k+g+st,()=>blob(k*1.7,g,st?1.2:.4)),c,x,y,z,r,r*sy,r,0,ry)}
 /* 同じ形をたくさん並べる(インスタンス) */
 im(key,g,mt,m,c){if(typeof W=='undefined'||!W||W.room||this.solo){const p=new T.Vector3(),q=new T.Quaternion(),s=new T.Vector3(),o=this.M.clone();this.M.multiply(m);this.as(mt,b=>b.put(geo(key,g),c));this.M.copy(o);return this}const e=W.im[key]||(W.im[key]={g,mt,m:[],c:[]});e.m.push(this.M.clone().multiply(m));e.c.push(c);return this}
 half(c,x,y,z,r,sy=1,sz=1,rx=0){return this.put(geo('h',()=>new T.SphereGeometry(1,SG(26),SG(12),0,PI*2,0,PI/2)),c,x,y,z,r,r*sy,r*sz,rx)}
 ring(c,x,y,z,r,t,rx=0,ry=0){return this.put(geo('t'+(t/r).toFixed(2),()=>new T.TorusGeometry(1,t/r,SG(8),SG(r<.12?16:30))),c,x,y,z,r,r,r,rx,ry)}
 roof(c,x,y,z,w,h,d,ry=0){return this.put(geo('p',prismG),c,x,y,z,w,h,d,0,ry)}
 turn(c,x,y,z,pr,s=24,sz=1){return this.put(lathe(smoothP(pr),s<13?s:SG(s)),c,x,y,z,1,1,sz)}
 /* 曲線にそった太さのある形 */
 tube(c,pts,w,o={}){const n=o.n==1?1:Math.round((o.n||8)*[.8,1.15,1.6][QL]),s=(o.s||8)<6?o.s:Math.round((o.s||8)*[.8,1.15,1.6][QL]),cv=new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(...p))),W1=typeof w=='function'?w:t=>{const i=t*(w.length-1),k=Math.min(w.length-2,i|0);return lerp(w[k],w[k+1],i-k)},v=[],f=[],out=new T.Vector3(),a=new T.Vector3(),b=new T.Vector3();for(let i=0;i<=n;i++){const t=i/n,p=cv.getPoint(t),d=cv.getTangent(t);o.o?out.copy(p).sub(_v.set(...o.o)):out.set(...(o.u||[0,0,1]));a.crossVectors(d,out).normalize();if(a.lengthSq()<.1)a.set(1,0,0);b.crossVectors(a,d).normalize();const r=Math.max(.0015,W1(t)),q=r*(o.f||1);for(let j=0;j<s;j++){const k=j/s*PI*2,C=Math.cos(k)*r,S=Math.sin(k)*q;v.push(p.x+a.x*C+b.x*S,p.y+a.y*C+b.y*S,p.z+a.z*C+b.z*S)}}for(let i=0;i<n;i++)for(let j=0;j<s;j++){const A=i*s+j,Q=i*s+(j+1)%s;f.push(A,A+s,Q,Q,A+s,Q+s)}for(const[e,g]of[[0,0],[n,1]]){const z=v.length/3,p=cv.getPoint(e/n);v.push(p.x,p.y,p.z);for(let j=0;j<s;j++)g?f.push(z,e*s+(j+1)%s,e*s+j):f.push(z,e*s+j,e*s+(j+1)%s)}return this.put(mesh3(v,f),c)}
 fan(c,pts){const v=[],f=[];pts.forEach(p=>v.push(...p));for(let i=1;i<pts.length-1;i++)f.push(0,i,i+1);return this.put(mesh3(v,f),c)}
 mesh(sh=true){const G=new T.Group();for(const k in this.ch){const a=this.ch[k];if(!a.length)continue;const n=a.reduce((s,q)=>s+q[4].length,0),g=new T.BufferGeometry();[['position',3],['normal',3],['color',3],['lp',3],['mt',1]].forEach(([nm,z],i)=>{if(k!='v'&&i>2)return;const A=new Float32Array(n*z);let o=0;for(const q of a){A.set(q[i],o);o+=q[i].length}g.setAttribute(nm,new T.BufferAttribute(A,z))});const m=new T.Mesh(g,k=='v'?matV:k=='w'?matWin:matLit);if(k=='v'&&sh)m.castShadow=m.receiveShadow=true;G.add(m)}return G}
}
const mk=f=>{const b=new B();f(b);return b.mesh()};
const free=o=>o.traverse(m=>{if(m.skeleton)m.skeleton.dispose();if(m.geometry&&!m.userData.keep)m.geometry.dispose();if(m.material&&m.material.map&&m.userData.own){m.material.map.dispose();m.material.dispose()}});
const hexC=k=>'#'+k.map(v=>Math.round(clamp(v,0,1)*255).toString(16).padStart(2,'0')).join('');const shade=(c,k)=>{const q=new T.Color(c);return hexC([q.r*k,q.g*k,q.b*k])},mixC=(a,b,t)=>{const q=new T.Color(a).lerp(new T.Color(b),t);return hexC([q.r,q.g,q.b])};
