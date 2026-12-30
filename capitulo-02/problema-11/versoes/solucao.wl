(* Problema 2.11 - Malabarismo Com Duas Bolas *)

(* Dados *)
g = 9.8;
h = 2.0;

(* Velocidade de lancamento e tempo de voo *)
v0 = Sqrt[2 g h];
T = 2 v0/g;

(* Resultado *)
Print["v0 = ", NumberForm[v0, {10, 2}], " m/s, voo = ", NumberForm[T, {10, 2}],
  " s, intervalo = ", NumberForm[T/2, {10, 2}], " s"];
