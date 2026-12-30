(* Dados *)
g = 9.8; v0 = 15.0; D = 9.0; H = 2.4;

(* Cálculo *)
Am = v0^2/g;
k = D^2/(2 Am);
th = Sort[ArcTan[T /. Solve[k T^2 - D T + (H + k) == 0, T]]];
R = Am Sin[2 th];

(* Resultado *)
Print["A_m = ", N[Am, 4], " m; angulos rente a trave = ", N[th*180/Pi, 3],
      " graus; alcances = ", N[R, 4], " m"];
Print["(a) apanhador agachado a no maximo ", N[Min[R] - D, 3], " m atras da trave"];
Print["(b) espectadores a mais de ", N[Am, 3], " m do penalti (", N[Am - D, 3], " m atras do gol)"];
