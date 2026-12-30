(* Problema 1.7 - Luz do Sol ate a Terra e Plutao *)

(* Dados *)
c = 3.00*^8;     (* m/s, velocidade da luz *)
ua = 1.496*^11;  (* m, unidade astronomica *)
destinos = {{"Terra", 1.0 ua}, {"Plutao", 39.5 ua}};

(* Calculo e resultado *)
Do[
  {nome, d} = destino;
  t = d / c;
  tempoStr = If[t < 3600, ToString[N[t/60, 3]] <> " min", ToString[N[t/3600, 3]] <> " h"];
  Print[nome, ": d = ", ScientificForm[N[d], 3], " m, t = ", ScientificForm[N[t], 3], " s (", tempoStr, ")"],
  {destino, destinos}
]
