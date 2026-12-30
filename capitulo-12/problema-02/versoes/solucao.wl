(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.2 *)
(* Placa Retangular e Disco *)

(* Dados *)
a = 2.0; b = 1.0; R = 1.0;

(* (a) placa retangular, eixo perpendicular pelo centro *)
IPlaca = Mean[Flatten[Table[x^2 + y^2, {x, -a/2, a/2, a/1200}, {y, -b/2, b/2, b/1200}]]];
ITeoricoPlaca = (a^2 + b^2)/12;

(* (b) disco, eixo diametral — integração analítica sobre o disco *)
IDisco = Integrate[y^2, {x, -R, R}, {y, -Sqrt[R^2 - x^2], Sqrt[R^2 - x^2]}] / (Pi R^2);
ITeoricoDisco = R^2/4;

(* Resultado *)
Print["(a) placa: I/M = ", N[IPlaca, 4], "; (a^2+b^2)/12 = ", N[ITeoricoPlaca, 4]];
Print["(b) disco: I_diam/M = ", N[IDisco, 4], "; R^2/4 = ", N[ITeoricoDisco, 4]];
