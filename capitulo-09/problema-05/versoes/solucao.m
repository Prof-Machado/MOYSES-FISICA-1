%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.5 · Uma Bola Contra Duas

%% Dados
r = linspace(0.05, 4, 400);   % r = m/m'

%% Cálculo
v1a = (r - 1) ./ (r + 1);
v3 = 2 * r ./ (r + 1);
v1 = v1a;
v1(r > 1) = v1a(r > 1).^2;
v2 = zeros(size(r));
v2(r > 1) = 2 * r(r > 1) .* (r(r > 1) - 1) ./ (r(r > 1) + 1).^2;

[~, k] = min(abs(r - 2.0));

%% Resultado
fprintf('m/m'' = 2: v1 = %.4f, v2 = %.4f, v3 = %.4f (unidades de v)\n', v1(k), v2(k), v3(k));

%% Gráfico
figure; hold on;
plot(r, v1, 'Color', [0.51 0.66 0.73], 'LineWidth', 2.5, 'DisplayName', 'partícula m');
plot(r, v2, 'Color', [0.29 0.43 0.50], 'LineWidth', 2.5, 'DisplayName', 'm'' do meio');
plot(r, v3, 'Color', [0.06 0.10 0.14], 'LineWidth', 2.5, 'DisplayName', 'última m''');
xline(1, '--', 'Color', [0.88 0.48 0.12], 'LineWidth', 1.2);
text(1.05, -0.85, 'm = m''', 'Color', [0.88 0.48 0.12]);
text(0.3, 1.6, '2 colisões', 'Color', [0.29 0.43 0.50]);
text(2.4, 1.0, '3 colisões', 'Color', [0.29 0.43 0.50]);
yline(0, 'Color', [0.06 0.10 0.14], 'LineWidth', 0.6);
xlabel('m / m'''); ylabel('velocidade final / v');
grid on; legend('show', 'FontSize', 9); hold off;
