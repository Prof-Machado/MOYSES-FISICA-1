(* Problema 12.20 - O Tambor E O Degrau *)

(* Dados *)
R = 1.0;

(* Cálculo *)
F[d_] := Sqrt[d (2 R - d)]/(R - d);

(* Resultado *)
Print["d = R/2: F/Mg = ", N[F[R/2], 4]];
