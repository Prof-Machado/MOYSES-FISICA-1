(* Problema 7.21 - A Escada Rolante *)

(* Dados *)
g = 9.8; m = 70.0;

(* Item (a) - potência mínima para 100 pessoas subirem em 60 s *)
Pa = 100*m*g*7.5/60;

(* Itens (b) e (c) - potência do motor com a escada em movimento *)
vz = 0.60*7.5/12;
P = m*g*vz;
W = P*10;

(* Resultado *)
Print["(a) ", NumberForm[N[Pa], {5, 1}], " W"];
Print["(b) P = ", NumberForm[N[P], {5, 2}], " W, W = ", NumberForm[N[W], {5, 1}], " J"];
Print["(c) ", NumberForm[N[P], {3, 0}], " W"];
