(* Dados *)
g = 9.8; th = 45 Degree;

(* Cálculo *)
v0 = g*2 / (2 Sin[th]);
A = v0^2 Sin[2 th]/g;
H = (v0 Sin[th])^2 / (2 g);

(* Resultado *)
Print["(b) v0 = ", N[v0, 3], " m/s; (c) A = ", N[A, 3], " m; conferencia A/H = ", N[A/H, 2]];
