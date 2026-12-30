(* Dados *)
g = 9.8; v0 = 10.0; xs = 6.0; ys = 2.0;

(* Cálculo *)
Am = v0^2/g;
yParabola = 0.5 (Am - xs^2/Am);
k = xs^2/(2 Am);
Ts = T /. Solve[k T^2 - xs T + (ys + k) == 0, T];
angulos = ArcTan[Ts] * 180/Pi;

(* Resultado *)
Print["ponto (", xs, ", ", ys, ") abaixo da parabola (", N[yParabola, 3],
      " m): angulos ", N[angulos, 4]];
