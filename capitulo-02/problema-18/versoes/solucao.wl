(* Problema 2.18 - Derivada da Integral *)

(* Dados *)
f[u_] := 1 + 0.5*u + 0.3*Sin[2*u];
a = 0.5;
x = 2.5;

(* Verificacao numerica: [F(x+h) - F(x)]/h -> f(x) quando h -> 0 *)
Do[
  razao = NIntegrate[f[u], {u, x, x + h}]/h;
  Print["h = ", h, ": [F(x+h)-F(x)]/h = ", NumberForm[razao, {6, 5}],
        "  (f(x) = ", NumberForm[f[x], {6, 5}], ")"],
  {h, {0.1, 0.01, 0.001}}
]
