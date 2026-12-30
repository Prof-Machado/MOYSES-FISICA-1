(* Problema 13.2 - Bloco e mola no carrinho acelerado *)

(* Dados *)
m = 1.0; k = 25.0; A = 2.5;

(* Calculo *)
x0 = m A/k;
w = Sqrt[k/m];
T = 2 Pi/w;
xmax = 2 x0;

(* Resultado *)
Print["x0 = ", NumberForm[N[x0], {3, 3}], " m"];
Print["T = ", NumberForm[N[T], {4, 3}], " s"];
Print["xmax = ", NumberForm[N[xmax], {3, 3}], " m"];
