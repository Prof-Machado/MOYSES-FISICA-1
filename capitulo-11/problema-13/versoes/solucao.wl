(* Problema 11.13 - Duas Massas Numa Mola *)

(* Dados *)
m = 1.0; v0 = 1.0; l0 = 1.0;
k = 6 m v0^2/l0^2;

(* Calculo *)
(* Momento angular: vTheta = 2 v0 (constante, independe de k) *)
vTheta = 2 v0;

(* Energia: vR^2 obtido isolando na conservacao de energia *)
vR2 = (m v0^2 + k l0^2/2)/m - vTheta^2;

(* Resultado *)
Print["v_theta = ", N[vTheta]];
Print["v_r^2   = ", N[vR2]];
