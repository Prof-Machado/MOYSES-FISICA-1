(* Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.4 *)
(* Diagonais do Cubo *)

(* Dados *)
d1 = {1, 1, 1}; d2 = {1, 1, -1};

(* Cálculo *)
c = (d1.d2)/(Norm[d1]*Norm[d2]);
angulo = ArcCos[c] * 180/Pi;

(* Resultado *)
Print["cos(phi) = ", c, " = ", N[c, 5]];
Print["ângulo entre as diagonais = ", N[angulo, 4], " graus"];
