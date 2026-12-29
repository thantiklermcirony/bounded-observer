# Checking R363 through R411

[Collection](README.md) · [Verifier](verify.py) · [Digest list](COLLECTION-SHA256SUMS.txt) · [Proof catalogue](https://github.com/thantiklermcirony/bounded-observer/blob/main/proofs/relay363.md) · [Download](https://github.com/thantiklermcirony/bounded-observer/raw/refs/heads/main/papers/Bounded-Observer-R363-R411.zip) · [ZIP digest](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/Bounded-Observer-R363-R411.zip.sha256)

From the extracted directory or the repository collection, use Python with assertions enabled.

```sh
python -B verify.py
python -B verify.py --portable
```

The first command checks every listed file, each study manifest, the R363 supplement and local links. The second also runs all 49 default checks, including the R369 numerical scripts. Install NumPy 2.3.5 and SciPy 1.16.2 for the hosted checks. R369 imports SciPy through the R368 reconstruction code. The initial hosted replay lacked this dependency. This packaging correction updates the instructions, the collection digest and the ZIP. All study files are unchanged. Use a trusted checkout. Each replay report lists its own environment. The local research environment used Python 3.11.9 and NumPy 2.3.3. Some optional numerical studies also require SciPy or other packages. Exact transcript comparisons can depend on the numerical libraries.

To rerun a calculation or compiler, enter that study directory. Read its README and `verify.py` first. Most support `python -B verify.py --numeric`. Where supported, use `python -B verify.py --lean PATH` with the absolute path to a prepared build of the [One Law formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal). The newer verifiers test the kernel source digest, Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. R366 and R369 contain no Lean sources.

The proof index matches 1,159 named declarations in 137 Lean files to their compiler reports. At assembly the final three studies were recompiled and their seven calculation transcripts replayed. Other studies carry their previous individual replay reports. A matching report checks the stated declaration within its assumptions. It cannot establish the experimental identification of those assumptions or certify a surrounding paper proof.

## Editorial record

The 30 December edition adds short reading guides for [R379](Where-we-stand-R379.md) and [R383](Where-we-stand-R383.md). It redirects 36 local links to the earlier edition at commit [15f96df](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/relay-2026-12-29) and formats equations in 305 Markdown pages for GitHub using the project’s formula converter. It refreshes the affected manifests. The original replay receipts continue to identify the pre-publication snapshots. The table below gives the manifest translation. No Lean source, numerical program, calculation log or PDF was altered in this step.

| Study | Earlier manifest | Public manifest |
|---|---|---|
| Draft-R367 | `d9b72b8712e525174e07445e14da68caf2a76cf6bef8284e3c8427b47f867184` | `4da83618ef4dc0d3745162e489b20be39d155fdbde22804e8d5efb73b81926b5` |
| Draft-R368 | `7509d252a74b4bb705d68710040cab954eec1a8ce25dabec03160bb79e237f68` | `4b03f27561243ac26e9d24cc14e556b05c6137710c6a8dd6b603870be69170b7` |
| Draft-R369 | `bc46f56cf1d36cffc303fe99f985b320c16001255dd5706b176a2b919c625fb0` | `1f5dac37df5f9a2b107801bd508f2dbe67c95b2d9071517bacac7fe2dc347719` |
| Draft-R370 | `3acf5c286ca6b3a4aadbef6ccd05d87e2fc963b1a5664727dc3a90758194ba09` | `6a4c5e5ac03996cd5d1dc96663f448df66b6f0b4f9e3101e93d5d17afd24cf0c` |
| Draft-R371 | `a4a2a9fdf88c0764d6c065880ec4d102b4feebab1e9b5ee3cfa87ade699a7b99` | `bb5b1a32683b829ebb02000affb2bd0c6eb8dc69bef21623a2d1145a576488b3` |
| Draft-R372 | `a5465313d04e1d7537d3db4ec808c0989944e2422f248e8ea9dd1398ce76abcd` | `dfb8538cc647d53d05f1d0d6e8244af893a81ac570afa5edd3fce906a02a008d` |
| Draft-R373 | `44fe29f4e6af40bd4ad435f5d75d9be158ef7824e811adce4cd174dd7b16f883` | `740284986cebf7d32b1db22715e4994f6cb9b185fe4228e9ce0024fbebf716e3` |
| Draft-R374 | `73ebc1c1183096d20428602076beddaa276592865fd05c7859f197b379a96016` | `dd6d0a76563d2d2f1fde88da23ec4745aef70458e52ba6628c7e5038b6a061db` |
| Draft-R375 | `8921154862e88bc3308e2c73e3694c7778da2bbc9c6077e7240f3d040fe1045e` | `d2ae5508fbf9fa37d17acb5938af1ef740130d7d5fb29c0303d7d1c2ba953a18` |
| Draft-R376 | `3c5c1cb162283ac99fdef95cf372d29208735e9a1d921d90a78d447e80d54e0b` | `6ec638559d3a98bb315523ba9cd2cac35fb935a09869dfe53d66f37e5af55def` |
| Draft-R377 | `614a85b849ed8cb4dfeb0240d7757ed47a50c4f765fedb440b13697e17914478` | `3a1285aafa01e0e67b5093476da1cafeb2f49c92a72654884be95398ee3d8324` |
| Draft-R378 | `602dd49491869e0f79b1c8c9ca53c2d5c105efcadffdac6be3d35133257295c2` | `34ce9cde275a041ea638ccc49fdadec7e078a366115d2e5086b9f8cb99a1bb59` |
| Draft-R379 | `cd733d6d60b06fec5ed2fd38365922884149f5737116751afe1e783aae483faf` | `98061cd5a0bd65d1b5e369342cfa881700ecbc9eccd60374426224f452498c1a` |
| Draft-R380 | `d4c3c8de063e96264a8809087826bc361fa0470c58baa29b4e67bbe25b3755a0` | `584391e71c45a66a5472ecaa751433a5c722144685eec28b32f70005916d88ba` |
| Draft-R381 | `dfa7806a2d3fc8c36b96722a439be2adb19d083d9b2f4691ab31e2c0819c97cd` | `4ebd6f36c27b5a87de96f56f47cc573cd336dccbeab521fa8a8b05d3408e76c9` |
| Draft-R382 | `12308ca639a7a0a5a4676736763f1e7688bcc9ead5487518c0556cce793e11ac` | `cc7b3ad09ca6d2f35879237235bab7acf6f9d717f55a50dcb695b4fd70426984` |
| Draft-R383 | `1fa66a6a698d46eeaea4629c725380a460877712fbd8e74b4b080b464d52cf9a` | `50624ad9fef110d48bf2e25ff3771441a5905ddca06a4b04a0c52a2f87ff5429` |
| Draft-R384 | `474d2ae6e172760fac2ca4b8e18fa7355792ead89cb6d9a68d48eadfad77cbab` | `5a412d5803d4a73e0ed0ab74094f37d7d959265864529c3faae3282f2eff8e0e` |
| Draft-R385 | `32681b986b339a2e91068f00c3d87ae176b6cc790c083ca7e7c258b6221ff641` | `fc1fe8e1979d7ab16b239424ad111c5295462f5c7da1c15a13900526d8e6efaa` |
| Draft-R386 | `4a07e0f2516faa561dd7d4211da7a1cf9910da10b63f2c35c5bc42b948a90185` | `746a870678cc601ba21f7a0f5944e0a79d27a05e317c1cc9faec9d3f81bb5ba1` |
| Draft-R387 | `e87a838d4913b7f667e2005d707337b6ffbd18eb06aa0bd14256dffe0fbfd83e` | `b8bf8aeedb93e6504f1e1e6e58084dcbbad667e1e651631cfaaa186aeb321fca` |
| Draft-R388 | `14e4243b2a7aa304de0b6c5d418634a925bc7564ec7479128893642877e8e6c8` | `81d1a4226955f3331caf1bc6985ff90aa9f65342aa514a722c88882a5d99f2a6` |
| Draft-R389 | `0c465b427a866c4fee9864001c4f9325bb13cfb9b873aff4f05ff4d0b7ac980a` | `069213608fca2473927c442a72ed00aadc1f8277f54a5640be77bee566622a92` |
| Draft-R390 | `6a0f55b2f731ac582cc0f03fa38e1a9aecf05efcdc27697245082d5dbc0fd1c0` | `b7b8c34dc285c525486015027b29b8511eac06016f0a4cd98ed79082f81a0dc3` |
| Draft-R391 | `51364ebc150f94163396dca806935c9821ce04b9c40c60cfaa3699551d77f9de` | `96632b32bb02e94f33f3d4756cf08f1e1db3a504c59f89a1cd6c2114aa8173bc` |
| Draft-R392 | `751e04bc1c6bf36cd03fd6d2544d9d5c79475c13aed77cbcb512d21350161be9` | `a7f9a3c0a04921da76df5263ea8c8fe8c37c4c98ed29d501d229763c24b2278f` |
| Draft-R393 | `6198a821d1179295d879b2e2964ec5afa139a50b2c5e9e01a7dba0b5779691e6` | `ed131a7b3042aafb4d9a50e94e5a3847d32637c83a16345cc7bf833f66666643` |
| Draft-R394 | `90f4da9d9de6cc24b5286566669189d1b8398a340eb24a3b7214200f1157a5aa` | `fcb2c25c71d60d3b185d4adee86be834b43036f1fde917a271a6900bc2af5715` |
| Draft-R395 | `f176e321af3a2cc4f189192bbc5a311b1b571ad3a800f15cfb8c24af43cdf053` | `5eb50aa6b5b022c4b210ea1fee67e8fb077d4495f7a79e961efca313498455bc` |
| Draft-R396 | `d850da26878b08d30ada218d84ddbb53fd49b82fd3d5e01e6ef2078972b93765` | `ec990ff96d275cfd882d68ec53a790d0ef517ce4cfb686fa9abc519458d53525` |
| Draft-R397 | `81208f9402957de958b72f640ada20a7531642802c67a754d04a93201c00baae` | `84c00217efec8ce239acb0548372f13c767edbfc30c6b1b9c5e0f5f0e4e34cda` |
| Draft-R398 | `19304d80278e773116a28fc5fce1aa2087670528c38e9bfd26b0b80c64fdf44a` | `8c0800932b68003872f162618fe805c3c21ee20abb94762ba2559b0887ffbfb0` |
| Draft-R399 | `0473edcbf4ad067d83db627e7a3c64443a86e7ab6c971ae4dc643253a1fede17` | `26f299d89c4a54dcbcb757c3b73896e147e225c16dd6c1e6bc9fb57d95b75a27` |
| Draft-R400 | `a21c664735255391918952180ed3a14822c738fbde1f0151b64154e5386cd515` | `4cb5555f89121e1a370111b16cfc3e0c3fc9c024dfe92081b4362aae3c0f091c` |
| Draft-R401 | `888b5ead1183ac1d52bb2be47f7bc02938b28246db70bc0874338efe0b57610a` | `cf6251dc6ae8b35d07dd86f8ca8b613de0cc9ecc06eb456af077170f861c5c4b` |
| Draft-R402 | `e689a9b24f98c120281698270eaf41e5ca3963f2a6994722489b3e680f5b82b9` | `a6134f3973b12273eee590ec9ea45eba3575bb3d4e945477ebe0c716f02270b8` |
| Draft-R403 | `337114a82712753c5856aa75c3480e40292bb60a9547ab8df970423a0e821b0a` | `06a5d366dadf3375203f19a537d4b09148e158eb211dd5d2287619d42124e0b1` |
| Draft-R404 | `f344d158cb936b6adb980f8437aef4b739b2c190c0a834826d1fe796e3659ad5` | `13df1554111ec85e5c4f5bb827c6ad40a3528689d46f08356fddeb044e2e2bb8` |
| Draft-R405 | `670c2a620c2b504e4847001d6c54923ecfd743a128c9f817a42bbbc0967892c3` | `3a3123a9001fe9d94b8fb8bfd6f2012efbdf1f7d94bcd65ba99096dc38a667f1` |
| Draft-R406 | `593a701a6bce8347e5a8128262b8acca6d75ec624d53a1c10777788e2576ce18` | `be0ce0793fd5969e5fc8456ecbeeae2822a984b42361fb3fc8ac50a8921c3169` |
| Draft-R407 | `44a84dfb4cd54542f3ec66aaeec482212803f881c1722e3fc8cc89affeb7a0be` | `48c9cddd69cbebdefbd651df1aae72ad2220923e57543223d784b86b1fcb7284` |
| Draft-R408 | `dfed2d00de8e7f32c56264536f0186c94b4da86341c951a7854a1f744b43f59f` | `796db43eb8e122cf7d2c1a69661bbde7d757e9b9bb5d995610c266e4a5da2b5e` |
| Draft-R409 | `737639a2ea99c46a87cafbcdfe9d508e9f171e2e73a76cec7150415bae797129` | `7193c3a3e68f3a324f3575217b4ef139baa22f536b63667d3391046aecb7499a` |
| Draft-R410 | `e471bf62bf90a9af986e6665d1cfea1082f80c5f329f783a03b24c616a32f271` | `12d15d4d59b354e92c59f32df8a6f835a6dd44b4682e90dbfd42fe2e0d977fc3` |
| Draft-R411 | `963940c48f60353847485ecff76ae66d597d44650d41a0c70727d8211c7c077a` | `3ec5a60c03456f101118c198fecfa232417e94bf6b005853b15a0cffd811aaed` |
