(* Dados *)
g = 9.8;

(* Cálculo *)
A = Norm[{14.5 + 1, 8}];
vy = Sqrt[2 g 20];
T = 2 vy/g;
vh = A/T;
theta = ArcTan[vh, vy] * 180/Pi;
v = Sqrt[vy^2 + vh^2];

(* Resultado *)
Print["alcance = ", N[A, 4], " m, T = ", N[T, 3], " s, vh = ", N[vh, 3], " m/s"];
Print["(a) theta = ", N[theta, 3], " graus"];
Print["(b) v = ", N[v, 3], " m/s = ", N[v*3.6, 3], " km/h"];
Print["(c) T = ", N[T, 3], " s"];
