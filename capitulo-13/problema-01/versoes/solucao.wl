(* Problema 13.1 - O cacador e o macaco, visto pelo macaco *)

(* Dados *)
g = 9.8; v0 = 40.0; l = 30.0; ang = 35 Degree;

(* Trajetorias no referencial do cacador *)
n = 100;
t = Table[k (l/v0)/(n - 1), {k, 0, n - 1}];
xb = v0 Cos[ang] t;
yb = v0 Sin[ang] t - g t^2/2;
xm = Table[l Cos[ang], {n}];
ym = l Sin[ang] - g t^2/2;

(* Resultado *)
tempoQueda = l/v0;
distFinal = Norm[{Last[xb] - Last[xm], Last[yb] - Last[ym]}];

Print["t = l/v0 = ", NumberForm[N[tempoQueda], {3, 3}], " s"];
Print["distancia final bala-macaco = ", ScientificForm[N[distFinal], 3], " m"];
