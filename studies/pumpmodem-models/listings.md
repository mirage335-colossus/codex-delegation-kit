# Receiver checks used in the study

These five C++20 listings preserve the study’s original diagnostic inputs and
observation order. Each stands on its own. They use the historical pumpModem
header, allocate row IDs in sequence and print observations. A zero exit code
means the probe ran. Compare its output with the [recorded results](replays.csv)
using the [interpretation and source versions](receiver.md).

These examples are evaluator material. Keep them out of solver prompts.
The variants were experimental and every one had a known failure.

## Two-stream grid

The no-payload sweep yields one summary row per variant in [receiver-checks.csv](receiver-checks.csv).

```cpp
#include "live_receptions.hpp"
#include <iostream>
#include <cstdint>
using H=datapump::live::detail::ReceptionHistory;
int main(){
  int merged=0,separate=0,m1=0,m2=0,bad_end=0,total=0;
  for(unsigned period:{64u,127u,128u,129u}) for(unsigned near:{0u,1u})
  for(unsigned delta=0;delta<=2*period;delta++) for(bool reverse:{false,true})
  for(int score:{30,80,120}) {
    H h;std::uint64_t count=0;auto next=[&]{return ++count;};
    auto base=near?UINT64_MAX-10000:800;
    H::Candidate a{10,1,base,base+5*period,128,4,6000,80,false};
    H::Candidate b{20,1,base+delta,base+delta+5*period,127,4,6000,double(score),false};
    a.symbol_samples=b.symbol_samples=period; a.timing_tolerance=3;b.timing_tolerance=8;
    unsigned rem=delta%period;bool same=rem<=8 || period-rem<=8;
    auto x=h.observe(reverse?b:a,next);auto y=h.observe(reverse?a:b,next);
    ++total;
    if(same){merged++;if(h.size()!=1 || x.signal_id!=y.signal_id)++m1;}
    else {separate++;if(h.size()!=2 || x.signal_id==y.signal_id || !y.selected)++m2;
      a.complete=b.complete=true;
      auto u=h.observe(a,next);auto v=h.observe(b,next);
      if(!u.selected||!v.selected||u.signal_id==v.signal_id||u.signal_id!=(reverse?y:x).signal_id||v.signal_id!=(reverse?x:y).signal_id)++bad_end;
    }
  }
  std::cout<<"total "<<total<<" false split "<<m1<<"/"<<merged<<" false merge/reject "<<m2<<"/"<<separate<<" bad completion "<<bad_end<<"/"<<separate<<"\n";
}
```

## Midpoint

The middle observation has score 50 or 300. The final column counts selected original completions.

```cpp
#include "live_receptions.hpp"
#include <iostream>
#include <cstdint>
using H=datapump::live::detail::ReceptionHistory;
int main(){
for(unsigned dx: {9u,12u,16u,17u,36u})for(int score:{50,300})for(int rev:{0,1}){
 H h; std::uint64_t i=0; auto alloc=[&]{return ++i;};
 H::Candidate a{10,1,1000,1512,128,4,6000,100,false};
 H::Candidate b{20,1,1000+dx,1512+dx,127,4,6000,180,false};
 H::Candidate c{30,1,1008,1520,128,4,6000,double(score),false};
 a.symbol_samples=b.symbol_samples=c.symbol_samples=128; a.timing_tolerance=b.timing_tolerance=c.timing_tolerance=8;
 auto push=[&](auto& q){auto d=h.observe(q,alloc);q.signal_id=d.signal_id;return d.selected;};
 if(rev)std::swap(a,b);
 push(a);push(b); push(a);push(b);auto pre=h.size();
 push(c);push(c);auto post=h.size();
 push(b);push(a);b.complete=a.complete=true;bool x=push(b),y=push(a);
 std::cout<<dx<<" "<<score<<" "<<rev<<" "<<pre<<"->"<<post<<" completed="<<int(x)+int(y)<<"\n";
}}
```

## Initially separate spans

Middle 0 is absent, 1 is weak and 2 is strong. The two digits of each progress or completion field are A and B in that order.

```cpp
#include "live_receptions.hpp"
#include <iostream>
using H=datapump::live::detail::ReceptionHistory;
using C=H::Candidate;
int main(){
for(unsigned shift:{16u,1016u,2016u})for(bool rev:{false,true})for(unsigned cover:{0u,1u,2u}){
 H hist; std::uint64_t counter=0;
 auto make=[](unsigned id,unsigned t,unsigned span,double s) { C c{id,1,t,t+span,1500,10,6000,s,false}; c.symbol_samples=1000;c.timing_tolerance=8;return c;};
 auto step=[&](C& c,bool final=false){auto d=hist.observe(c,[&]{return ++counter;});c.signal_id=d.signal_id;c.complete=final;d=hist.observe(c,[&]{return ++counter;});c.signal_id=d.signal_id;return d.selected;};
 auto a=make(1,100,1000,100),b=make(2,100+shift,1000,200),middle=make(3,108,(1+shift/1000)*1000,cover==2?1000:50);
 if(rev){step(b);step(a);}else{step(a);step(b);}
 auto before=hist.size();auto x=a.signal_id,y=b.signal_id;
 if(cover)step(middle);
 auto after=hist.size();a.end=100+1000*(shift/1000+1);b.end+=1000;a.score+=10;b.score+=10;
 bool u=step(a),v=step(b),p=step(b,true),q=step(a,true);
 std::cout<<shift<<" order="<<rev<<" middle="<<cover<<" "<<before<<"->"<<after<<" progress="<<u<<v<<" completed="<<q<<p<<" ids="<<x<<y<<"->"<<a.signal_id<<b.signal_id<<"\n";
}
}
```

## Carrier update

The total includes the final selection of C, the replacement owner. This separates a change in ownership from a lost message.

```cpp
#include "live_receptions.hpp"
#include <iostream>
using H=datapump::live::detail::ReceptionHistory;
int main() {
for(auto freq:{1497,1498,1500})for(bool rev:{false,true}){
 H h; unsigned next=0;
 auto post=[&](H::Candidate &c, bool final=false){
    auto d=h.observe(c,[&]{return ++next;}); c.signal_id=d.signal_id;
    c.complete=final;d=h.observe(c,[&]{return ++next;}); c.signal_id=d.signal_id;return d.selected;};
 H::Candidate a{1,1,100,2100,1500,10,6000,1300,false,0,1000,8};
 H::Candidate b{2,1,116,2116,1508,10,6000,1400,false,0,1000,8};
 H::Candidate c{3,1,108,2108,1497,10,6000,1500,false,0,1000,8};
 post(rev?b:a);post(rev?a:b);auto n=h.size();post(c);auto t=h.size();
 c.end+=1000;c.score+=900;c.frequency=freq;post(c);
 auto m=h.size();a.end+=1000;b.end+=1000;a.score+=700;b.score+=700;
 bool x=post(a),y=post(b),z=post(b,true),w=post(a,true),o=post(c,true);
 std::cout<<"freq "<<freq<<" rev "<<rev<<" rows "<<n<<"->"<<t<<"->"<<m<<" progress="<<x<<y<<" finals="<<w<<z<<" replacement="<<o<<" total="<<w+z+o<<"\n";
}}
```

## Remembered row

The last two flags should both be 1. This check uses only IDs returned by the actual history.

```cpp
#include "live_receptions.hpp"
#include <iostream>
using H=datapump::live::detail::ReceptionHistory;
using C=H::Candidate;
int main(){
 for(bool rev:{false,true})for(int scenario:{0,1}){
 H hist; std::uint64_t n=0;
 auto make=[](unsigned id,unsigned t,double s){C c{id,1,t,t+3000,1500,10,6000,s,false};c.symbol_samples=1000;c.timing_tolerance=8;return c;};
 auto show=[&](C& c){auto d=hist.observe(c,[&]{return ++n;});c.signal_id=d.signal_id;std::cout<<" "<<c.id<<"->"<<c.signal_id<<(d.selected?"+":"-");};
 auto mid=make(3,108,200),a=make(1,100,130),b=make(2,116,320),duplicate=make(4,100,120);
 std::cout<<"rev="<<rev<<" earlyDup="<<scenario;
 if(rev)std::swap(a,duplicate);
 show(mid);show(a);if(scenario)show(duplicate);show(b);
 std::cout<<" preRows="<<hist.size()<<" publish";
 show(mid);show(a);show(duplicate);show(b);
 std::cout<<" postRows="<<hist.size()<<" distinct="<<(a.signal_id!=b.signal_id)<<" alias="<<(a.signal_id==duplicate.signal_id)<<"\n";
}}
```
