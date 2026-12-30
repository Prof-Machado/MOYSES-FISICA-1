(* Problema 4.4 -- No Entre Duas Polias *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
t1 = ArcTan[0.75];
t2 = Pi/2 - t1;

(* Calculo *)
horiz1 = 1.5 Cos[t1];
horiz2 = 2.0 Cos[t2];
vert = 1.5 Sin[t1] + 2.0 Sin[t2];

(* Resultado *)
Print["theta1 = ", NumberForm[t1 180/Pi, {4, 2}], ", theta2 = ", NumberForm[t2 180/Pi, {4, 2}], " graus"];
Print["horizontal: ", NumberForm[horiz1, {5, 4}], " = ", NumberForm[horiz2, {5, 4}],
  "; vertical: ", NumberForm[vert, {5, 4}], " = 2.5"];
