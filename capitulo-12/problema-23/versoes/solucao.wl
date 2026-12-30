(* Problema 12.23 - A Pilha De Blocos *)

(* Dados *)
l = 1.0; nBlocos = 6;

(* Cálculo *)
over = Table[l/(2 k), {k, 1, nBlocos - 1}];        (* avanço do bloco k (do topo) sobre o de baixo *)
x = ConstantArray[0, nBlocos];                      (* borda direita de cada bloco (x[[1]] = o de baixo) *)
Do[x[[i]] = x[[i - 1]] + over[[nBlocos - i + 1]], {i, 2, nBlocos}];
d = x[[nBlocos]] - x[[1]];
dFormula = (l/2) Sum[1/k, {k, 1, nBlocos - 1}];

(* Resultado *)
Print["N = ", nBlocos, ": d = ", N[d, 4], " l (formula: (l/2) H_", nBlocos - 1, " = ", N[dFormula, 4], " l)"];
