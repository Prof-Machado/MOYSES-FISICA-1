(* Problema 2.6 - Aceleracao Crescente a = bt *)

(* Dados *)
b = 1/2;
t = 10.0;

(* Calculo simbolico *)
vExpr = Integrate[b*tau, {tau, 0, tt}] /. tt -> \[FormalT];
xExpr = Integrate[(b/2)*tau^2, {tau, 0, tt}] /. tt -> \[FormalT];

v10 = vExpr /. \[FormalT] -> t;
x10 = xExpr /. \[FormalT] -> t;

(* Resultado *)
Print["v(t) = ", vExpr];
Print["x(t) = ", xExpr];
Print["v(10) = ", NumberForm[N[v10], {10, 0}], " m/s, x(10) = ", NumberForm[N[x10], {10, 1}], " m"];
