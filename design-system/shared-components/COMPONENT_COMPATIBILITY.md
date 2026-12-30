# 七風格相容性矩陣

每格依序列來源、契約與執行時狀態。JSON 同時列出每格的必需／選用／條件槽、實際槽、指標及宿主。
Tooltip 整組依能力啟用。Input 一般提示可在核准實底外置。靜態表格只在列或控制元件具操作時使用互動狀態。
停用焦點只適用於仍可聚焦的自訂 aria-disabled 控件。矩陣的四種組合格只記靜態來源覆蓋。

| 簡記 | 狀態 |
|---|---|
| N | NATIVE_SUPPORTED |
| P | CONTRACT_PROPOSED |
| M | MIGRATION_REQUIRED |
| U | UNSUPPORTED |
| R | RUNTIME_UNVERIFIED |

## primaryButton

| 狀態 | S01 | S02 | S03 | S04 | S05 | S06 | S07 |
|---|---|---|---|---|---|---|---|
| `default` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `hover` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `active` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `focusVisible` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `disabled` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |

其餘狀態為 U/U，完整狀態列及各槽的宿主見 JSON。

## secondaryButton

| 狀態 | S01 | S02 | S03 | S04 | S05 | S06 | S07 |
|---|---|---|---|---|---|---|---|
| `default` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `hover` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `active` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `focusVisible` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `disabled` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |

其餘狀態為 U/U，完整狀態列及各槽的宿主見 JSON。

## link

| 狀態 | S01 | S02 | S03 | S04 | S05 | S06 | S07 |
|---|---|---|---|---|---|---|---|
| `default` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `hover` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `active` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `focusVisible` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |

其餘狀態為 U/U，完整狀態列及各槽的宿主見 JSON。

## card

| 狀態 | S01 | S02 | S03 | S04 | S05 | S06 | S07 |
|---|---|---|---|---|---|---|---|
| `default` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |

其餘狀態為 U/U，完整狀態列及各槽的宿主見 JSON。

## input

| 狀態 | S01 | S02 | S03 | S04 | S05 | S06 | S07 |
|---|---|---|---|---|---|---|---|
| `default` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `hover` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `active` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `focusVisible` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `disabled` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `error` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `errorFocusVisible` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `error+focusVisible` | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R |

其餘狀態為 U/U，完整狀態列及各槽的宿主見 JSON。

## tab

| 狀態 | S01 | S02 | S03 | S04 | S05 | S06 | S07 |
|---|---|---|---|---|---|---|---|
| `default` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `hover` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `active` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `focusVisible` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `selected` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `disabled` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `selected+focusVisible` | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R |
| `hover+selected` | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R |
| `active+selected` | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R |

其餘狀態為 U/U，完整狀態列及各槽的宿主見 JSON。

## badge

| 狀態 | S01 | S02 | S03 | S04 | S05 | S06 | S07 |
|---|---|---|---|---|---|---|---|
| `default` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `positive` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `warning` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `negative` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `information` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |

其餘狀態為 U/U，完整狀態列及各槽的宿主見 JSON。

## tooltip

| 狀態 | S01 | S02 | S03 | S04 | S05 | S06 | S07 |
|---|---|---|---|---|---|---|---|
| `default` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |

其餘狀態為 U/U，完整狀態列及各槽的宿主見 JSON。

## dataTable

| 狀態 | S01 | S02 | S03 | S04 | S05 | S06 | S07 |
|---|---|---|---|---|---|---|---|
| `default` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `hover` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `focusVisible` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `selected` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |
| `selected+focusVisible` | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R |
| `hover+selected` | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R | U/P/R |

其餘狀態為 U/U，完整狀態列及各槽的宿主見 JSON。

## chartContainer

| 狀態 | S01 | S02 | S03 | S04 | S05 | S06 | S07 |
|---|---|---|---|---|---|---|---|
| `default` | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R | N/N/R |

其餘狀態為 U/U，完整狀態列及各槽的宿主見 JSON。

## 來源移轉格

| 風格 | 來源綁定 | 缺口 | 槽 |
|---|---|---|---|
| — | — | 無待處理來源移轉 | — |

[逐格 JSON](COMPONENT_COMPATIBILITY.json) · [移轉計畫](MIGRATION_PLAN.md)
