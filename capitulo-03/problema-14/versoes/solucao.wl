(* Dados *)
g = 9.8; v0 = 15.0; X = 15.0; Y = 1.8;

(* Cálculo e Resultado *)
k = g X^2/(2 v0^2);
Ts = Sort[T /. Solve[k T^2 - X T + (Y + k) == 0, T]];
Do[
  th = ArcTan[T];
  vx = v0 Cos[th];
  tempoAteX = X/vx;
  vy = v0 Sin[th] - g tempoAteX;
  tau = Max[Re[tau0 /. Solve[-g/2 tau0^2 + vy tau0 + Y == 0, tau0]]];
  dv = 5.5/tau - vx;
  Print["theta = ", N[th*180/Pi, 3], " graus: vx = ", N[vx, 3], ", vy = ", N[vy, 3],
        ", tau = ", N[tau, 3], " s, dv min = ", N[dv, 3], " m/s"],
  {T, Ts}
]
