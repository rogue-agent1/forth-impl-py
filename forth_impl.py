#!/usr/bin/env python3
"""Forth interpreter — stack machine with word definitions."""
class Forth:
    def __init__(self):self.stack=[];self.words={};self.output=[]
    def run(self,text):
        tokens=text.split();i=0
        while i<len(tokens):
            t=tokens[i]
            if t==":":
                name=tokens[i+1];body=[];i+=2
                while tokens[i]!=";":body.append(tokens[i]);i+=1
                self.words[name.lower()]=body;i+=1;continue
            self._exec(t.lower());i+=1
        return self.output
    def _exec(self,t):
        if t in self.words:
            for w in self.words[t]:self._exec(w)
            return
        if t=="+":b,a=self.stack.pop(),self.stack.pop();self.stack.append(a+b)
        elif t=="-":b,a=self.stack.pop(),self.stack.pop();self.stack.append(a-b)
        elif t=="*":b,a=self.stack.pop(),self.stack.pop();self.stack.append(a*b)
        elif t=="/":b,a=self.stack.pop(),self.stack.pop();self.stack.append(a//b)
        elif t=="dup":self.stack.append(self.stack[-1])
        elif t=="drop":self.stack.pop()
        elif t=="swap":self.stack[-1],self.stack[-2]=self.stack[-2],self.stack[-1]
        elif t=="over":self.stack.append(self.stack[-2])
        elif t=="rot":a=self.stack.pop(-3);self.stack.append(a)
        elif t==".":self.output.append(str(self.stack.pop()))
        elif t==".s":self.output.append(str(self.stack))
        else:
            try:self.stack.append(int(t))
            except:
                try:self.stack.append(float(t))
                except:raise ValueError(f"Unknown: {t}")
def main():
    f=Forth();f.run("3 4 + .");print(f.output)
    f2=Forth();f2.run(": square dup * ; 5 square .");print(f2.output)
if __name__=="__main__":main()
