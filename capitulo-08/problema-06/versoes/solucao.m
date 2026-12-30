%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.6
%% O Salto do Mocinho

%% Dados (massas em kg, velocidades em m/s)
mTras   = 600; vTrasAntes = 10;
mMoco   = 60;  vMocoAntes = 6;
mFrente = 60;  vFrenteAntes = 10;

%% Cálculo
Vt = (mTras * vTrasAntes - mMoco * vMocoAntes) / mTras;
vm = Vt + vMocoAntes;
Vf = (mTras * vFrenteAntes + mMoco * vm) / (mTras + mFrente);

%% Resultado
fprintf('carrinho de tras: %.2f m/s\n', Vt);
fprintf('mocinho: %.2f m/s\n', vm);
fprintf('carrinho da frente: %.3f m/s\n', Vf);
