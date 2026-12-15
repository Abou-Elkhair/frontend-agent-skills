# Frontend Agent Skills

تسع مهارات هندسية لتحويل التصاميم المعتمدة إلى تطبيقات قابلة للاختبار والنشر. استخدم **Full-Stack Engineer** لإدارة التنفيذ الكامل أو اختر مهارة واحدة لمهمة محددة.

[المهارات](#المهارات) · [Codex](#codex) · [Claude](#claude) · [Claude Code](#claude-code) · [الاختبارات](#الاختبارات)

## من التصميم إلى التنفيذ

المكتبة مستقلة عن [مكتبة التصميم](https://github.com/Abou-Elkhair/agent-skills). افتح مستودع التطبيق الذي ستعمل عليه وحدّد مكان ملفات التصميم أو رابط Figma وصلاحيات الوصول. تظل ملفات التصميم الأصلية كما هي.

| المدخلات | كيف تُستخدم؟ |
| --- | --- |
| وثيقة المتطلبات وقائمة المهام والصلاحيات | تحديد النطاق وقواعد العمل واختبارات القبول |
| خرائط التنقل وانتقالات الحالة | تنفيذ المسارات والتعامل مع الأخطاء والرجوع |
| الشاشات وملفات Figma وقيم التصميم | مطابقة الواجهات والمكوّنات والحركة بالعربية والإنجليزية |
| ملفات `handoff.json` | تتبّع الإصدارات والموافقات وربط كل شاشة باختبارها |

### مثال لمشروع كامل

```text
$fullstack-engineer
استخدم ملفات التصميم المعتمدة في ux/ لبناء موقع الشركة بالعربية والإنجليزية.
حافظ على التصميم وأضف معرض المشاريع وصفحات التفاصيل ورابط طلب عرض سعر عبر واتساب.
أنشئ فرعًا منفصلًا واختبر الموقع ثم ارفع الفرع وافتح طلب دمج.
استخدم بيئة المعاينة الحالية فقط، وأرسل رابطها مع نتائج الاختبار.
لا تدمج الفرع أو تنشر على الإنتاج قبل موافقتي.
```

عند غياب خدمة أو صلاحية، توضّح المهارة ما تم تنفيذه وما بقي دون تحقق. تحتاج عمليات GitHub والنشر إلى حسابات وصلاحيات مناسبة. تثبيت المهارات وحده لا يمنح هذه الصلاحيات.

## المهارات

| المهارة | وظيفتها | مثال على طلب |
| --- | --- | --- |
| [Full-Stack Engineer](skills/fullstack-engineer/SKILL.md) | تنسيق التنفيذ الكامل من التصميم المعتمد حتى معاينة الإصدار. | ابنِ الموقع من ملفات التصميم المعتمدة واختبره وتوقّف عند المعاينة. |
| [Software Architecture](skills/software-architecture/SKILL.md) | اختيار بنية المشروع والتقنيات وتوثيق القرارات. | قارن موقعًا ثابتًا وتطبيقًا بخادم لموقع شركة ثنائي اللغة. |
| [Frontend Engineering](skills/frontend-engineering/SKILL.md) | تنفيذ الشاشات المعتمدة ودعم العربية والإنجليزية وتوافق المقاسات. | نفّذ معرض المشاريع من Figma مع الحفاظ على الفلاتر بعد الرجوع. |
| [Backend Engineering](skills/backend-engineering/SKILL.md) | بناء واجهات البرمجة ومنطق العمل والصلاحيات والتكاملات. | نفّذ إرجاع طلب للمطوّر مع التحقق من المراجع ورقم النسخة. |
| [Database Engineering](skills/database-engineering/SKILL.md) | تصميم البيانات وترحيلها ومراجعة الأداء وخطة الاستعادة. | أضف سجلًا للمراجعات من دون تعطيل قراءة الحالات الحالية. |
| [Software Testing](skills/software-testing/SKILL.md) | اختبار الوظائف والواجهات والتكاملات وتوثيق النتائج. | اختبر تعارض الموعد وتأكد أن الحجز الأصلي يظل قائمًا. |
| [Application Security](skills/application-security/SKILL.md) | تطبيق الضوابط الدفاعية وحماية بيانات العملاء وأسرار المشروع. | راجع من يحق له قراءة تعليقات المراجع الداخلية في التصدير. |
| [GitHub Workflow](skills/github-workflow/SKILL.md) | إدارة الفروع والسحب والحفظ والرفع وطلبات الدمج. | اسحب آخر تحديث بأمان، وارفع تعديلات المعرض في فرع منفصل وافتح طلب دمج دون دمجه. |
| [DevOps & Deployment](skills/devops-deployment/SKILL.md) | إعداد بيئات النشر والمعاينة والتحقق من الإصدار واستعادته. | انشر نسخة معاينة فقط واختبر روابط المشاريع باللغتين. |

## Codex

انسخ الرسالة التالية لتثبيت المجموعة كلها. لتثبيت مهارة واحدة، احتفظ بمسارها فقط. يتطلب المستودع الخاص حساب GitHub لديه صلاحية القراءة.

```text
$skill-installer
Install these skills for all my projects from https://github.com/Abou-Elkhair/frontend-agent-skills on main.
skills/fullstack-engineer
skills/software-architecture
skills/frontend-engineering
skills/backend-engineering
skills/database-engineering
skills/software-testing
skills/application-security
skills/github-workflow
skills/devops-deployment
Skip installed skills, preserve all existing UI/UX skills and verify the installed folders.
```

اكتب `$` واختر المهارة. جرّب `$github-workflow` مع الطلب «راجع حالة الفرع والتغييرات المحلية من غير تعديل».

## Claude

نزّل المستودع من **Code → Download ZIP** ثم فكّ الضغط. من داخل `skills` اضغط مجلد كل مهارة على حدة، مثل `frontend-engineering.zip`. احتفظ بملف `SKILL.md` والمجلدات المرافقة داخله. من [Plugins](https://claude.ai/plugins) اختر **Add → Upload plugin** أو **Customize → Skills → Upload a skill** حسب الواجهة. فعّل المهارة واطلب استخدامها بالاسم.

## Claude Code

تحقّق أولًا من `/skills`. للربط المحلي على macOS أو Linux، استنسخ المستودع مرة واحدة أو افتح النسخة الموجودة.

```sh
git clone https://github.com/Abou-Elkhair/frontend-agent-skills.git
cd frontend-agent-skills
```

نفّذ ما يلي من جذر المستودع. يتخطى الأمر أي اسم موجود ويحافظ على بقية المهارات.

```sh
mkdir -p "$HOME/.claude/skills"
for source in "$PWD"/skills/*; do
  [ -f "$source/SKILL.md" ] || continue
  target="$HOME/.claude/skills/${source##*/}"
  if [ ! -e "$target" ] && [ ! -L "$target" ]; then
    ln -s "$source" "$target"
  fi
done
```

استدعِ `/fullstack-engineer` أو اكتب `/` متبوعًا باسم مجلد المهارة. احتفظ بالمستودع في مكانه وحدّث النسخة المرتبطة محليًا باستخدام `git pull --ff-only` من الفرع الصحيح. النسخ المستوردة يدويًا تحتاج إلى تحديث منفصل.

إذا كانت أداتك تدعم [Agent Skills](https://agentskills.io/specification)، استورد مجلد المهارة كاملًا. تختلف إمكانية تشغيل الأوامر والوصول إلى التصميم والنشر باختلاف الأداة.

## الاختبارات

استخدم Python 3.9 أو أحدث وGit لتشغيل الاختبارات من جذر المستودع. تشمل التجارب مستودعًا مؤقتًا محليًا وملفات تسليم تجريبية.

```sh
python3 -B -m unittest discover -s tests -v
```

لفحص ملفات تسليم مشروع محدد، استبدل المسار أدناه بمجلد المراحل. الفحص للقراءة فقط ويعيد الرمز 2 عند وجود تنبيهات. راجع محتوى القرارات بصريًا ووظيفيًا قبل الاعتماد.

```sh
python3 skills/fullstack-engineer/scripts/inspect_ux.py /path/to/project/ux
```

راجع [سيناريوهات التحقق](tests/scenarios.md) عند تجربة المهارات في بيئة جديدة. لا تغطي اختبارات المكتبة وحدها جودة التطبيق الذي ستبنيه أو صحة نشره.
