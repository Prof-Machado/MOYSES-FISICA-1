(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.14 · O 3º Estágio do Saturno V *)

(* Dados *)
dm = 105000/475;
F = 90000*9.8;
M0 = 138000;
Mf = 33000;

(* Cálculo *)
ve = F/dm;
dv = ve*Log[M0/Mf];

(* Resultado *)
Print["dm/dt = ", N[dm, 4], " kg/s"];
Print["(a) ve = ", N[ve, 4], " m/s"];
Print["(b) dv = ", N[dv, 4], " m/s = ", N[dv*3.6, 5], " km/h"];
