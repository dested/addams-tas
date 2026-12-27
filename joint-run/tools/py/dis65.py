"""65816 disassembler that follows the program from what really ran (coverage with register widths) -> /tmp/s/dis.txt"""
import sys, numpy as np
rom=open('/w/lab/new/addams-snes.sfc','rb').read()
OPS="""BRK b|ORA (d,x)|COP b|ORA s|TSB d|ORA d|ASL d|ORA [d]|PHP|ORA #m|ASL A|PHD|TSB a|ORA a|ASL a|ORA l
BPL r|ORA (d),y|ORA (d)|ORA (s),y|TRB d|ORA d,x|ASL d,x|ORA [d],y|CLC|ORA a,y|INC A|TCS|TRB a|ORA a,x|ASL a,x|ORA l,x
JSR a|AND (d,x)|JSL l|AND s|BIT d|AND d|ROL d|AND [d]|PLP|AND #m|ROL A|PLD|BIT a|AND a|ROL a|AND l
BMI r|AND (d),y|AND (d)|AND (s),y|BIT d,x|AND d,x|ROL d,x|AND [d],y|SEC|AND a,y|DEC A|TSC|BIT a,x|AND a,x|ROL a,x|AND l,x
RTI|EOR (d,x)|WDM b|EOR s|MVP v|EOR d|LSR d|EOR [d]|PHA|EOR #m|LSR A|PHK|JMP a|EOR a|LSR a|EOR l
BVC r|EOR (d),y|EOR (d)|EOR (s),y|MVN v|EOR d,x|LSR d,x|EOR [d],y|CLI|EOR a,y|PHY|TCD|JML l|EOR a,x|LSR a,x|EOR l,x
RTS|ADC (d,x)|PER R|ADC s|STZ d|ADC d|ROR d|ADC [d]|PLA|ADC #m|ROR A|RTL|JMP (a)|ADC a|ROR a|ADC l
BVS r|ADC (d),y|ADC (d)|ADC (s),y|STZ d,x|ADC d,x|ROR d,x|ADC [d],y|SEI|ADC a,y|PLY|TDC|JMP (a,x)|ADC a,x|ROR a,x|ADC l,x
BRA r|STA (d,x)|BRL R|STA s|STY d|STA d|STX d|STA [d]|DEY|BIT #m|TXA|PHB|STY a|STA a|STX a|STA l
BCC r|STA (d),y|STA (d)|STA (s),y|STY d,x|STA d,x|STX d,y|STA [d],y|TYA|STA a,y|TXS|TXY|STZ a|STA a,x|STZ a,x|STA l,x
LDY #x|LDA (d,x)|LDX #x|LDA s|LDY d|LDA d|LDX d|LDA [d]|TAY|LDA #m|TAX|PLB|LDY a|LDA a|LDX a|LDA l
BCS r|LDA (d),y|LDA (d)|LDA (s),y|LDY d,x|LDA d,x|LDX d,y|LDA [d],y|CLV|LDA a,y|TSX|TYX|LDY a,x|LDA a,x|LDX a,y|LDA l,x
CPY #x|CMP (d,x)|REP b|CMP s|CPY d|CMP d|DEC d|CMP [d]|INY|CMP #m|DEX|WAI|CPY a|CMP a|DEC a|CMP l
BNE r|CMP (d),y|CMP (d)|CMP (s),y|PEI d|CMP d,x|DEC d,x|CMP [d],y|CLD|CMP a,y|PHX|STP|JML [a]|CMP a,x|DEC a,x|CMP l,x
CPX #x|SBC (d,x)|SEP b|SBC s|CPX d|SBC d|INC d|SBC [d]|INX|SBC #m|NOP|XBA|CPX a|SBC a|INC a|SBC l
BEQ r|SBC (d),y|SBC (d)|SBC (s),y|PEA a|SBC d,x|INC d,x|SBC [d],y|SED|SBC a,y|PLX|XCE|JSR (a,x)|SBC a,x|INC a,x|SBC l,x""".replace('\n','|').split('|')
assert len(OPS)==256
def off(a): return ((a>>16&0x7f)<<15|a&0x7fff) if a&0x8000 else None
def dec(a,m8,x8):
    o=off(a); op=OPS[rom[o]]; n,_,arg=op.partition(' '); k=1; txt=''; tgt=None
    def v(c): return int.from_bytes(rom[o+1:o+1+c],'little')
    base=arg.strip('()[],xyA').split(')')[0].split(']')[0].split(',')[0]
    if arg=='' or arg=='A': pass
    elif arg=='#m': c=1 if m8 else 2; k+=c; txt=f'#${v(c):0{2*c}x}'
    elif arg=='#x': c=1 if x8 else 2; k+=c; txt=f'#${v(c):0{2*c}x}'
    elif arg=='b': k=2; txt=f'#${v(1):02x}'
    elif arg=='r': k=2; d=v(1); d-=256*(d>127); tgt=a&0xff0000|(a+2+d)&0xffff; txt=f'${tgt:06x}'
    elif arg=='R': k=3; d=v(2); tgt=a&0xff0000|(a+3+d)&0xffff; txt=f'${tgt:06x}'
    elif arg=='v': k=3; txt=f'${rom[o+2]:02x},${rom[o+1]:02x}'
    elif 'l' in arg: k=4; t=v(3); txt=arg.replace('l',f'${t:06x}'); tgt=t if n in('JSL','JML') else None
    elif 'a' in arg: k=3; t=v(2); txt=arg.replace('a',f'${t:04x}'); tgt=(a&0xff0000|t) if op in('JSR a','JMP a') else None
    elif 's' in arg: k=2; txt=arg.replace('s',f'${v(1):02x},s')
    else: k=2; txt=arg.replace('d',f'${v(1):02x}')
    return n,txt,k,tgt
if __name__=='__main__':
    seen={}; todo=[]
    for f in sys.argv[1:]:
        c=np.load(f); 
        for a in np.nonzero(c)[0]:
            a=int(a)
            if off(a) is None or a>>16&0x7f>=0x20: continue
            fl=int(c[a]); todo.append((a&0x7fffff,(fl&0x20)!=0,(fl&0x10)!=0,1))
    ran={a for a,_,_,_ in todo}; xr={}
    todo.reverse()
    while todo:
        a,m,x,live=todo.pop()
        while a not in seen and off(a) is not None and off(a)<len(rom)-4:
            n,t,k,tg=dec(a,m,x)
            if n=='JSR' and tg in (0x94f0,0x94bb): t+='   ; snd '+rom[off(a)+3:off(a)+6].hex()
            seen[a]=(n,t,k,m,x,a in ran); op=rom[off(a)]
            if n=='SEP': p=rom[off(a)+1]; m=m or p&0x20!=0; x=x or p&0x10!=0
            if n=='REP': p=rom[off(a)+1]; m=m and not p&0x20; x=x and not p&0x10
            if tg is not None:
                xr.setdefault(tg,[]).append(a); 
                if tg not in ran: todo.insert(0,(tg,m,x,0))
            if n in('BRA','BRL','JMP','JML','RTS','RTL','RTI','STP') : break
            if n=='JSR' and tg in (0x94f0,0x94bb): k+=3
            nx=a&0xff0000|(a+k)&0xffff
            if nx in ran and nx in seen: break
            a=nx
            if a in ran: break
    with open('/tmp/s/dis.txt','w') as fo:
        last=None
        for a in sorted(seen):
            n,t,k,m,x,l=seen[a]
            if last is not None and a!=last: fo.write('\n')
            if a in xr: fo.write('; <- '+' '.join('%x'%z for z in sorted(set(xr[a]))[:10])+(f' +{len(set(xr[a]))-10}' if len(set(xr[a]))>10 else '')+'\n')
            fo.write(f"{a:06x}{' ' if l else '?'}{'m' if m else 'M'}{'x' if x else 'X'} {n} {t}\n"); last=a+k
    print(len(seen),'instructions,',len(ran),'ran')
