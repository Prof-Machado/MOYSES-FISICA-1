(* Problema 13.3 - A bola no caminhao *)

(* Dados *)
A = 3.0; g = 9.8; v = 8.0;

(* Calculo *)
th = ArcTan[A/g];
tFinal = 2 v/Norm[{A, g}];
xFinal = v Sin[th] tFinal - A tFinal^2/2;
yFinal = v Cos[th] tFinal - g tFinal^2/2;

(* Resultado *)
Print["theta = ", NumberForm[N[th 180/Pi], {3, 1}], " graus"];
Print["retorno: x = ", ScientificForm[N[xFinal], 3], ", y = ", ScientificForm[N[yFinal], 3]];
