# CP07 Input 來源移轉

只改下列 11 格元件來源。值依序為明色／暗色。九筆 alias 改成直接綁定，原有效參照、primitive 與色值逐項保留。

| 風格 | 來源鍵 | 移轉前 | 移轉後的語意參照與值 |
|---|---|---|---|
| S01 | `input.hover` | `componentRef → secondaryButton.hover` | `fg → color.text.primary` #182536／#EAF2FF<br>`bg → color.action.secondary.hover` #E6EEF7／#24354A<br>`border → color.border.control` #627A92／#748BA3<br>`hint → color.text.secondary` #465970／#B6C6D9 |
| S01 | `input.active` | `componentRef → secondaryButton.active` | `fg → color.text.primary` #182536／#EAF2FF<br>`bg → color.action.secondary.active` #DCE8F4／#2C4057<br>`border → color.border.control` #627A92／#748BA3<br>`hint → color.text.secondary` #465970／#B6C6D9 |
| S01 | `input.focusVisible` | `componentRef → secondaryButton.focusVisible` | `fg → color.text.primary` #182536／#EAF2FF<br>`bg → color.action.secondary.fill` #FFFFFF／#172231<br>`border → color.border.control` #627A92／#748BA3<br>`focus → color.focus.indicator` #12628A／#78CBF2<br>`hint → color.text.secondary` #465970／#B6C6D9 |
| S01 | `input.error` | 鍵不存在 | `fg → color.text.primary` #182536／#EAF2FF<br>`bg → color.surface.primary` #FFFFFF／#172231<br>`border → color.semantic.negative` #952C32／#FF9F9B<br>`marker → color.semantic.negative` #952C32／#FF9F9B<br>`messageFg → color.semantic.negative` #952C32／#FF9F9B |
| S01 | `input.errorFocusVisible` | 鍵不存在 | `fg → color.text.primary` #182536／#EAF2FF<br>`bg → color.surface.primary` #FFFFFF／#172231<br>`border → color.semantic.negative` #952C32／#FF9F9B<br>`marker → color.semantic.negative` #952C32／#FF9F9B<br>`messageFg → color.semantic.negative` #952C32／#FF9F9B<br>`focus → color.focus.indicator` #12628A／#78CBF2 |
| S02 | `input.hover` | `componentRef → secondaryButton.hover` | `fg → color.text.primary` #271F19／#FBF2E3<br>`bg → color.action.secondary.hover` #F5E9DC／#3B3029<br>`border → color.border.control` #806859／#AE9580<br>`hint → color.text.secondary` #625245／#DCCBB9 |
| S02 | `input.active` | `componentRef → secondaryButton.active` | `fg → color.text.primary` #271F19／#FBF2E3<br>`bg → color.action.secondary.active` #EEDCCA／#493B30<br>`border → color.border.control` #806859／#AE9580<br>`hint → color.text.secondary` #625245／#DCCBB9 |
| S02 | `input.focusVisible` | `componentRef → secondaryButton.focusVisible` | `fg → color.text.primary` #271F19／#FBF2E3<br>`bg → color.action.secondary.fill` #FFFDFC／#29211D<br>`border → color.border.control` #806859／#AE9580<br>`focus → color.focus.indicator` #764327／#F3C69D<br>`hint → color.text.secondary` #625245／#DCCBB9 |
| S03 | `input.hover` | `componentRef → secondaryButton.hover` | `fg → color.text.primary` #202039／#F4F2FF<br>`bg → color.action.secondary.hover` #EEECFF／#302B52<br>`border → color.border.control` #6F6798／#9290BE<br>`hint → color.text.secondary` #4D4D6C／#C9C6E7 |
| S03 | `input.active` | `componentRef → secondaryButton.active` | `fg → color.text.primary` #202039／#F4F2FF<br>`bg → color.action.secondary.active` #E5DFFF／#3D3462<br>`border → color.border.control` #6F6798／#9290BE<br>`hint → color.text.secondary` #4D4D6C／#C9C6E7 |
| S03 | `input.focusVisible` | `componentRef → secondaryButton.focusVisible` | `fg → color.text.primary` #202039／#F4F2FF<br>`bg → color.action.secondary.fill` #FFFFFF／#191931<br>`border → color.border.control` #6F6798／#9290BE<br>`focus → color.focus.indicator` #4D2997／#D2B5FF<br>`hint → color.text.secondary` #4D4D6C／#C9C6E7 |

錯誤訊息及標記使用已驗證的實底。仍適用的一般提示使用外置 `color.surface.primary`，並保留描述 ID。S01 兩個新錯誤綁定省略獨立 `hint` 和 `messageBg`。可見修正文字、`aria-invalid` 及 `aria-describedby` 為實作契約。

22 個新增主題配對收錄於 S01–S03 的 COLOR_PAIRING.md，完整斷言見元件盤點。
