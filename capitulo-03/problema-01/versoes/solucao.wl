(* Dados *)
g = 9.8; d = 30.0; h = 15.0;
v0list = {40, 30, 22};

(* Cálculo *)
theta = ArcTan[d, h];
distancia = Sqrt[d^2 + h^2];

(* Resultado *)
Do[
  ts = distancia/v0;
  y = h - g*ts^2/2;
  Print["v0 = ", v0, " m/s: t* = ", N[ts, 3], " s, y_bala = y_macaco = ", N[y, 3], " m"],
  {v0, v0list}
]
