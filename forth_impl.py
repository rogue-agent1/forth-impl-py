#!/usr/bin/env python3
"""Forth interpreter with dictionary, loops, conditionals."""
import sys

class Forth:
    def __init__(self):
        self.stack=[]; self.rstack=[]; self.dict={}; self.compiling=False; self.current_def=[]
        self.builtins={
            '+':lambda:self.push(self.pop()+self.pop()),
            '-':lambda:(b:=self.pop(),a:=self.pop(),self.push(a-b)),
            '*':lambda:self.push(self.pop()*self.pop()),
            '/':lambda:(b:=self.pop(),a:=self.pop(),self.push(a//b)),
            'mod':lambda:(b:=self.pop(),a:=self.pop(),self.push(a%b)),
            '.':lambda:print(self.pop(),end=' '),
            'cr':lambda:print(),
            'dup':lambda:self.push(self.stack[-1]),
            'drop':lambda:self.pop(),
            'swap':lambda:(self.stack[-1],self.stack[-2]):=(self.stack[-2],self.stack[-1]),
            'over':lambda:self.push(self.stack[-2]),
            'rot':lambda:(a:=self.pop(),b:=self.pop(),c:=self.pop(),self.push(b),self.push(a),self.push(c)),
            '=':lambda:self.push(-1 if self.pop()==self.pop() else 0),
            '<':lambda:(b:=self.pop(),a:=self.pop(),self.push(-1 if a<b else 0)),
            '>':lambda:(b:=self.pop(),a:=self.pop(),self.push(-1 if a>b else 0)),
            '.s':lambda:print(f"<{len(self.stack)}> {' '.join(str(x) for x in self.stack)}"),
            'emit':lambda:print(chr(self.pop()),end=''),
        }
    def push(self,v): self.stack.append(v)
    def pop(self): return self.stack.pop()
    def execute(self,words):
        i=0
        while i<len(words):
            w=words[i].lower()
            if w==':': self.compiling=True; self.current_def=[]; i+=1; continue
            if w==';':
                name=self.current_def[0]; body=self.current_def[1:]
                self.dict[name]=body; self.compiling=False; i+=1; continue
            if self.compiling: self.current_def.append(w); i+=1; continue
            if w=='do':
                limit=self.pop(); start=self.pop()
                loop_body=[]; depth=1; i+=1
                while i<len(words) and depth>0:
                    if words[i].lower()=='do': depth+=1
                    if words[i].lower()=='loop': depth-=1
                    if depth>0: loop_body.append(words[i])
                    i+=1
                for j in range(start,limit):
                    self.push(j); self.execute(loop_body)
                continue
            if w in self.builtins: self.builtins[w]()
            elif w in self.dict: self.execute(self.dict[w])
            else:
                try: self.push(int(w))
                except: print(f"? {w}")
            i+=1

if __name__ == "__main__":
    f=Forth()
    programs=[
        "3 4 + .",
        ": square dup * ;",
        "7 square .",
        ": factorial dup 1 > if dup 1 - factorial * then ;",
        "10 1 do dup . loop cr",
    ]
    for p in programs:
        print(f"  > {p}")
        f.execute(p.split())
        print()
