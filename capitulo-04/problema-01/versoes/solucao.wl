(* Problema 4.1 -- Tres Forcas Em Equilibrio *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
F1 = {-3.25895576, -0.87358646};
F2 = {8.31861996, 3.29573875};
F3 = -(F1 + F2);

(* Calculo *)
ang[a_, b_] := ArcCos[a.b/(Norm[a] Norm[b])];
r = {Norm[F1]/Sin[ang[F2, F3]], Norm[F2]/Sin[ang[F3, F1]], Norm[F3]/Sin[ang[F1, F2]]};

(* Resultado *)
Print["verificacao com forcas de exemplo: ", NumberForm[r, {8, 6}]];
Print["F1 + F2 + F3 = 0: triangulo de forcas, angulos internos 180-theta_ij"];
Print["|F1|/sin(theta_23) = |F2|/sin(theta_31) = |F3|/sin(theta_12)"];
