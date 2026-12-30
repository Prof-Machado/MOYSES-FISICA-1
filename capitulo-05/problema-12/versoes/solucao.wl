(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.12 *)
(* Blocos Em Dois Planos Inclinados *)

(* Dados *)
g = 9.8; m1 = 20.0; m2 = 40.0; m3 = 60.0;
s30 = Sin[30 Degree]; s60 = Sin[60 Degree];

(* Cálculo *)
a = (m3 g s60 - (m1 + m2) g s30)/(m1 + m2 + m3);
t1 = m1 (g s30 + a);
t3 = m3 (g s60 - a);
verificacao = (t3 - t1 - m2 g s30) - m2 a; (* deve ser ~0 (equilíbrio de m2) *)

(* Resultado *)
Print["a  = ", N[a, 4], " m/s^2"];
Print["T1 = ", N[t1, 4], " N"];
Print["T2 = T3 = ", N[t3, 4], " N"];
Print["verificação (m2): ", N[verificacao]];
