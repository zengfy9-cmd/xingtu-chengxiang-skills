# Three.js 3D 工业质感配方（二创自 CloudAI-X/threejs-skills）

提炼自 `CloudAI-X/threejs-skills`（`threejs-materials`、`threejs-lighting`、`threejs-labels`、`threejs-interaction`、`threejs-animation`），确保单文件 HTML 在零构建工具下也能渲染出接近产品发布会水准的 3D 画面。

## 1. 零构建 CDN 加载策略
单文件 HTML 使用经典 UMD `three@0.147.0`（单次请求、无 ESM CORS 陷阱、离线缓存友好）：
```html
<script src="https://cdn.jsdelivr.net/npm/three@0.147.0/build/three.min.js"></script>
```
初始化 WebGLRenderer 时务必开启抗锯齿与截图缓冲：
```js
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.15;
```

## 2. 三点式展馆布光（暗夜工坊 ↔ 展馆白瓷双套配色）
- **环境柔光 (`AmbientLight`)**：暗夜 `0.55` / 白瓷 `0.95`
- **主方向光 (`DirectionalLight`)**：斜上方 `(10, 14, 12)` 打出立体受光面与明暗交界线
- **轮廓冷光 (`PointLight`)**：背侧 `(-8, 5, -8)` 冰蓝 `0x38bdf8`，勾勒金属边缘高光
- **暖色补光 (`PointLight`)**：侧前方 `(8, 3, 8)` 暖琥珀 `0xf59e0b`，增加机械工业温度

## 3. 材质区分（让零件一眼像真东西）
- **拉丝金属（刹车盘/齿轮/推杆）**：`MeshStandardMaterial({ color: 0xcbd5e1, metalness: 0.85, roughness: 0.25 })`
- **烤漆重点件（刹车卡钳/核心壳）**：`MeshPhysicalMaterial({ color: 0xdc2626, metalness: 0.25, roughness: 0.2, clearcoat: 0.9 })`
- **半透明导流管（液压油管/数据管）**：`MeshPhysicalMaterial({ color: 0x93c5fd, transparent: true, opacity: 0.32, roughness: 0.1 })`
- **摩擦/发热反馈件**：动态调节 `material.emissive.setRGB(heat, heat * 0.25, 0)` 与 `emissiveIntensity`

## 4. 爆炸拆解视图（Exploded View）标准写法
每个可拆解部件维护基准位置 `basePos` 和爆炸偏移 `explodeOffset`，在动画循环里用阻尼线性插值平滑过渡：
```js
const factor = exploded ? 1 : 0;
part.explodeFactor += (factor - part.explodeFactor) * 0.09;
part.group.position.copy(part.basePos).addScaledVector(part.explodeOffset, part.explodeFactor);
```

## 5. 锐利不糊字的 3D 投影标牌（继承自 `threejs-labels`）
把 3D 部件锚点每帧通过 `worldPos.project(camera)` 映射到顶层 HTML 胶囊标牌，彻底规避 Canvas 贴图字发虚，同时点击标牌可直接触发零件高亮与底部原理卡切换。
