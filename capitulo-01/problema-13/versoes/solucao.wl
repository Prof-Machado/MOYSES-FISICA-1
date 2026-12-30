(* Problema 1.13 - Uranio-238 desde a origem do universo *)

(* Dados *)
t = 4.5*^9;   (* anos, meia-vida do U-238 *)
tUniverso = 10*^9;    (* anos, idade do universo *)

(* Calculo *)
resta = 2^(-tUniverso/t);

(* Resultado *)
Print["resta ", N[resta, 3], ", desintegrou ", N[1 - resta, 3]];
