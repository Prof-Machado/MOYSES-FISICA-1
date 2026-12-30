(* Problema 4.10 -- Escorregadeira E Piscina *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
g = 9.8; a = 30 Degree; L = 3;

(* Calculo *)
v = Sqrt[2 g Sin[a] L];
vx = v Cos[a]; vy = v Sin[a];
t = (-vy + Sqrt[vy^2 + 2 g L])/g;

(* Resultado *)
Print["v = ", NumberForm[v, {5, 3}], " m/s, t = ", NumberForm[t, {5, 3}],
  " s, x = ", NumberForm[vx*t, {4, 2}], " m"];
