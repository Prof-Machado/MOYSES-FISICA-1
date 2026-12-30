(* Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.6 *)
(* Corpo no Aro Preso a uma Mola *)

(* Dados *)
m = 0.3; R = 1.0; k = 200.0; g = 9.8;

(* Geometria *)
A = {R*Sin[60 Degree], -R*Cos[60 Degree]};
C = {0, R};
dL = 2*R - Norm[A - C];      (* compressão da mola em B *)
h = R*(1 - Cos[60 Degree]);  (* altura de queda *)

(* Energias *)
Uel = 0.5*k*dL^2;
Ug = m*g*h;
E = Uel + Ug;
v = Sqrt[2*E/m];

(* Resultado *)
Print["CA = ", N[Norm[A - C], 5], " m, compressão = ", N[dL, 5], " m"];
Print["Uel = ", N[Uel, 4], " J, Ug = ", N[Ug, 4], " J"];
Print["v_B = ", N[v, 3], " m/s"];
