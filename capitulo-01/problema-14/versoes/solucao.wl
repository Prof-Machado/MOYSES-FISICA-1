(* Problema 1.14 - Idade de uma rocha *)

(* Dados *)
t = 4.5*^9;         (* anos, meia-vida do U-238 *)
massaU = 1.58; molarU = 238;    (* g, g/mol *)
massaPb = 0.342; molarPb = 206; (* g, g/mol *)

(* Calculo *)
nU = massaU / molarU;
nPb = massaPb / molarPb;
idade = t * Log[1 + nPb/nU] / Log[2];

(* Resultado *)
Print["N_Pb/N_U = ", N[nPb/nU, 4]];
Print["t = ", ScientificForm[N[idade], 3], " anos"];
