(* Problema 3.27 -- Atravessando O Rio *)

(* Dados *)
vBarco = 2.5; vRio = 1.5;

(* (a) Remar perpendicular a margem *)
tA = 1/vBarco;
deriva = vRio tA;

(* (b) Remar direto ao ponto / remar e caminhar *)
tDireto = 1/Sqrt[vBarco^2 - vRio^2];
tRemarAndar = tA + deriva/6;

(* Resultado *)
Print["(a) ", NumberForm[tA*60, {2, 0}], " min, ",
  NumberForm[deriva*1000, {3, 0}], " m rio abaixo"];
Print["(b) remar direto ao ponto: ", NumberForm[tDireto*60, {2, 0}], " min"];
Print["(b) remar e caminhar:      ", NumberForm[tRemarAndar*60, {2, 0}], " min"];
