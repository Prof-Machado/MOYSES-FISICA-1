(* Problema 7.14 - Trabalhos Virtuais *)

(* Dados *)
g = 9.8;
m1 = 3.0; l1 = 0.4; l2 = 0.6;
d = 1*10^-3;

(* Item (a) - braços l1, l2 *)
m2a = m1*l1/l2;
dWa = (-m1*l1 + m2a*l2)*g*d;

(* Item (b) - ângulos 30 e 60 graus *)
t1 = 30*Degree;
t2 = 60*Degree;
m2b = m1*Sin[t1]/Sin[t2];
dWb = (m2b*Sin[t2] - m1*Sin[t1])*g*d;

(* Resultado *)
Print["(a) m2 = ", NumberForm[N[m2a], {5, 4}], ": dW = ", ScientificForm[N[dWa], 2]];
Print["(b) m2 = ", NumberForm[N[m2b], {5, 4}], ": dW = ", ScientificForm[N[dWb], 2]];
