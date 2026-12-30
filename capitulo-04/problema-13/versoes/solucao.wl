(* Problema 4.13 -- Pendulo No Dispositivo Giratorio *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
g = 9.8; d = 0.10; l = 0.20; m = 0.05; th = 30 Degree;

(* Calculo *)
w = Sqrt[g Tan[th]/(d + l Sin[th])];
T = m g/Cos[th];
ladoEsq = T Sin[th];
ladoDir = m w^2 (d + l Sin[th]);

(* Resultado *)
Print["exemplo: omega = ", NumberForm[w, {4, 3}], " rad/s, T = ", NumberForm[T, {5, 4}], " N"];
Print["conferencia: T sen(theta) = ", NumberForm[ladoEsq, {5, 5}],
  " = m w^2 r = ", NumberForm[ladoDir, {5, 5}]];
