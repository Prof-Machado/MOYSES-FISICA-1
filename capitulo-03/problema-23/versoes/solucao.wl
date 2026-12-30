(* Problema 3.23 -- Quanto Tempo A Roda Girou *)

(* Dados: aceleracao (3 min), regime (w constante), freada (4 min) *)
thetaTotal = 1080; w = 180; tAcel = 3; tFreada = 4;

(* Calculo *)
tc = (thetaTotal - 0.5 w tAcel - 0.5 w tFreada)/w;
tTotal = tAcel + tc + tFreada;

(* Resultado *)
Print["tempo em regime = ", N[tc], " min"];
Print["tempo total     = ", N[tTotal], " min"];
