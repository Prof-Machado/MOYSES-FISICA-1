(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.19 · O Caminhão-Tanque *)

(* Dados *)
M = 8000.0; mu = 20.0; ve = 15.0; mc = 0.02; v0 = 10.0; g = 9.8;

(* Cálculo *)
(* EDO m dv/dt = mu*ve - mc*m*g, com mu = rho*lambda, integrada de t=0 a t=60 *)
sol = NDSolve[{v'[t] == mu*ve/(M - mu*t) - mc*g, v[0] == v0}, v, {t, 0, 60}];
vNumerico = v[60] /. sol[[1]];
vFormula = v0 - mc*g*60 + ve*Log[M/(M - mu*60)];

(* Resultado *)
Print["v(60 s) numérico = ", NumberForm[vNumerico, {6, 4}], "; fórmula = ", NumberForm[vFormula, {6, 4}], " m/s"];
