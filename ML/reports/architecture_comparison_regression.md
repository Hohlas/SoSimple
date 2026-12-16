# Architecture Comparison Report (REGRESSION)

**Дата**: 2026-03-11 19:47
**Задача**: Регрессия (target = predict)
**Loss**: Huber Loss (delta=1.0)
**Early stopping**: на val pearson_r (patience=10)
**Фреймворк**: PyTorch
**Optimizer**: AdamW (lr=1e-3, weight_decay=1e-4)

---

## 1. Сводная таблица

| Модель | Val Pearson r | MAE | RMSE | R² | DirAcc | Параметры | Время (с) | Best Epoch |
|--------|-------------|--------|-------|-------|--------|-----------|-----------|------------|
| bilstm ⭐ | **0.3236** | 0.1083 | 0.1819 | 0.1033 | 0.9748 | 147,073 | 408.8 | 25 |
| cnn1d | **0.2518** | 0.1047 | 0.1863 | 0.0595 | 0.9748 | 41,473 | 92.0 | 9 |
| transformer | **0.1143** | 0.1097 | 0.1922 | -0.0017 | 0.9748 | 69,889 | 390.4 | 1 |
| hybrid | **0.2825** | 0.1030 | 0.1845 | 0.0774 | 0.9748 | 83,073 | 104.4 | 7 |

---

## 2. Visualizations

### bilstm



### cnn1d



### transformer



### hybrid



---

## 3. Сводное сравнение



---

## 4. Выводы

**Лучшая модель**: bilstm (Pearson r = 0.3236)
