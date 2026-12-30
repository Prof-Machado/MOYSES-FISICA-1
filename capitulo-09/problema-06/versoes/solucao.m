%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.6 · Transferência De Energia

%% Dados
lam = logspace(-2, 2, 400);
mm = logspace(-2, 2, 2001);

%% Cálculo
f1 = 4 * lam ./ (1 + lam).^2;
f2 = 16 * lam ./ (1 + sqrt(lam)).^4;
fx = 16 * mm.^2 * 9 ./ ((1 + mm).^2 .* (mm + 9).^2);
[~, imax] = max(fx);

%% Resultado
fprintf('lambda = 9: f direto = %.3f; f com m'''' ótimo = %.3f; m'''' ótimo numérico = %.3f (sqrt 9 = 3)\n', ...
    4 * 9 / 100, 16 * 9 / 256, mm(imax));

%% Gráfico
figure; hold on;
semilogx(lam, f1, 'Color', [0.51 0.66 0.73], 'LineWidth', 2.5, 'DisplayName', '(a) choque direto');
semilogx(lam, f2, 'Color', [0.06 0.10 0.14], 'LineWidth', 2.5, 'DisplayName', '(b) com m'''' = sqrt(mm'')');
plot(1, 1, 'o', 'Color', [0.88 0.48 0.12]);
text(1.15, 0.93, 'lambda = 1: f = 1', 'Color', [0.88 0.48 0.12]);
xlabel('\lambda = m''/m'); ylabel('fração f da energia');
ylim([0 1.08]); grid on; legend('show', 'FontSize', 9); hold off;
