#!/usr/bin/env python3
"""Exact values on certified thin cylinders; m circumference >=3, n axial length >=2."""
def lower(m,n):
 return (m*(n+1)+2*(m%2)+2)//3

def fixed_circumference(m,n):
 if m==3:return n+2
 if m==4:return 6 if n==3 else 3*n//2+1
 if m==5:return lower(m,n)
 if m==6:return 2*(n+1)+(n%2)
 if m==7:return lower(m,n)+(n==3)
 if m==8:return lower(m,n)+(n==3 or (n>=17 and n%6==5))
 if m==9:return lower(m,n)+(n==3)
 if m==10:return lower(m,n)+(n==3 or n%6==5)
 if m==11:return lower(m,n)+(n==3)
 if m==12:return 4*(n+1)+(2 if n==3 else (n%4==3))
 raise ValueError('circumference not certified')

def fixed_length(m,n):
 if n==2:return m+(m%2)
 if n==3:return (3*m+1)//2
 if n==4:return lower(m,n)
 if n==5:return 2*m+(m%4!=0)
 if n==6:return lower(m,n)
 raise ValueError('axial length not certified')

def number(m,n):
 if not(m>=3 and n>=2):raise ValueError('requires m>=3,n>=2')
 if m<=12:
  x=fixed_circumference(m,n)
  if n<=6:assert x==fixed_length(m,n)
  return x
 return fixed_length(m,n)

if __name__=='__main__':
 for m in range(3,13):
  print(m,[number(m,n) for n in range(2,21)])
