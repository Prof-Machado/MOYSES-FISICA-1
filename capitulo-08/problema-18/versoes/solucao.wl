(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.18 · A Gota Que Cresce *)

(* Dados *)
g = 9.8;

(* Cálculo *)
(* EDO dv/dt = -g - 3 v/t, integrada de t = 1e-3 até t = 3, com v(0) = 0 *)
sol = NDSolve[{v'[t] == -g - 3 v[t]/t, v[10^-3] == 0}, v, {t, 10^-3, 3}];
vFinal = v[3] /. sol[[1]];

(* Resultado *)
Print["v(3 s) numérico = ", NumberForm[vFinal, {5, 3}], " m/s; -g/4 * 3 = ", NumberForm[-g/4*3, {5, 3}], " m/s"];
