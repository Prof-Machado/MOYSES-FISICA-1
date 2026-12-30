(* Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.8 *)
(* Potencial no Semiespaço *)

(* Dados *)
F0 = 2.0; k = 3.0;
U[x_, y_, z_] := F0*z + 0.5*k*(x^2 + y^2);
ponto = {x -> 0.4, y -> -0.7, z -> 1.2};

(* Cálculo (gradiente simbólico avaliado no ponto) *)
grad = Grad[U[x, y, z], {x, y, z}] /. ponto;
esperado = {-k*0.4, -k*(-0.7), -F0};

(* Resultado *)
Print["-grad U = ", -grad];
Print["esperado  = ", esperado];
Print["(a) F = (-kx, -ky, -F0)   (b) constante ao longo de Oz"];
Print["(c) elástica no plano xy   (d) z = C/F0 - k/(2F0)*(x^2+y^2): paraboloides"];
