(* Problema 2.13 - A Bola De Volei E A Rede *)

(* Dados *)
g = 9.8;
t1 = 0.3;
t2 = 1.7;

(* (a) Velocidade de lancamento *)
v0 = g (t1 + t2)/2;

(* (b) Altura maxima *)
hmax = v0^2/(2 g);

(* (c) Altura da rede *)
zrede = g t1 t2/2;

(* Resultado *)
Print["(a) v0 = ", NumberForm[v0, {10, 1}], " m/s"];
Print["(b) h max = ", NumberForm[hmax, {10, 2}], " m"];
Print["(c) rede = ", NumberForm[zrede, {10, 2}], " m"];
