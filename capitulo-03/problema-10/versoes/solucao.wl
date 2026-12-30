(* Dados *)
g = 9.8; v0 = 7.0; X = 3.0; Y = 1.05;

(* Cálculo *)
k = g X^2 / (2 v0^2);
Ts = Sort[T /. Solve[k T^2 - X T + (Y + k) == 0, T]];

(* Resultado *)
Do[
  theta = ArcTan[T];
  Print["theta = ", N[theta*180/Pi, 3], " graus"],
  {T, Ts}
]
