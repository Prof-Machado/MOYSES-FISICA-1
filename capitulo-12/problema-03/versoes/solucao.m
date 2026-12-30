%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.3
%% Anel Circular (Lâmina)

%% Dados
r1 = 0.4; r2 = 1.0;

%% Integração numérica: M e Iz do anel
r = linspace(r1, r2, 200001);
w = 2 * pi * r;
M = trapz(r, w);
Iz = trapz(r, w .* r.^2);

%% Resultado
fprintf('Iz/M = %.5f; (r1^2+r2^2)/2 = %.5f\n', Iz / M, (r1^2 + r2^2) / 2);

%% Tabela de casos particulares
fprintf('\ncaso            eixo perpendicular   diametro\n');
fprintf('anel            M(r1^2+r2^2)/2       M(r1^2+r2^2)/4\n');
fprintf('disco (r1=0)    M R^2/2              M R^2/4\n');
fprintf('aro (r1=r2)     M R^2                M R^2/2\n');
