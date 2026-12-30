(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.2 · O Modelo Corpuscular Da Luz *)

(* Dados *)
v1 = 1.0;
v2 = 1.33;
theta1 = 40 Degree;

(* Cálculo *)
(* Conservação da componente tangencial do momento: v1 sin(theta1) = v2 sin(theta2) *)
theta2 = ArcSin[v1*Sin[theta1]/v2];
n12 = Sin[theta1]/Sin[theta2];

(* Resultado *)
Print["theta2 = ", NumberForm[theta2/Degree, {10, 2}], " graus; sin t1/sin t2 = ",
  NumberForm[n12, {10, 3}], " = v2/v1 = ", NumberForm[v2/v1, {10, 3}]];
Print["v1 sin(theta1) = v2 sin(theta2)  (componente tangencial conservada)"];
Print["n12 = sin(theta1)/sin(theta2) = v2/v1: maior na água"];
