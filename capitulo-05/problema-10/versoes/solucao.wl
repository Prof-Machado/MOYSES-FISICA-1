(* Problema 5.10 -- Tres Massas e Tres Polias *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
g = 9.8; m1 = 1.0; m2 = 3.0; m3 = 2.0;

(* Sistema linear *)
(* Newton em cada massa (a positivo para cima) + vinculo do fio: a1+a2+2 a3=0 *)
mat = {{m1, 0, 0, -1}, {0, m2, 0, -1}, {0, 0, m3, -2}, {1, 1, 2, 0}};
vec = {-m1*g, -m2*g, -m3*g, 0};

{a1, a2, a3, t} = LinearSolve[mat, vec];

(* Resultado *)
Print["a1 = ", NumberForm[N[a1], {3, 2}], " m/s^2 (+ para cima)"];
Print["a2 = ", NumberForm[N[a2], {3, 2}], " m/s^2 (+ para cima)"];
Print["a3 = ", NumberForm[N[a3], {3, 2}], " m/s^2 (+ para cima)"];
Print["T  = ", NumberForm[N[t], {4, 2}], " N"];
