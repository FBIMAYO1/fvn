# ============================================================
# 《落日地平线》- 剧本（完整版VN修正版）
# ============================================================

# ============================================================
# 立绘变换 - 防止重叠
# ============================================================
transform left:
    xalign 0.2 yalign 1.0

transform center:
    xalign 0.5 yalign 1.0

transform right:
    xalign 0.8 yalign 1.0

transform farleft:
    xalign 0.05 yalign 1.0

transform farright:
    xalign 0.95 yalign 1.0

# ============================================================
# 角色图片定义
# ============================================================
image hanze normal = Image("images/characters/hanze.png", yalign=1.0)
image linlin normal = Image("images/characters/linlin.png", yalign=1.0)
image chenghui normal = Image("images/characters/chenghui.png", yalign=1.0)
image xingzhu normal = Image("images/characters/xingzhu.png", yalign=1.0)
image weimu normal = Image("images/characters/weimu.png", yalign=1.0)

# ============================================================
# 聊天头像（从立绘裁剪头部）
# ============================================================
image hanze_head = Transform("images/characters/hanze.png", crop=(230, 20, 350, 330))
image linlin_head = Transform("images/characters/linlin.png", crop=(230, 20, 350, 330))
image chenghui_head = Transform("images/characters/chenghui.png", crop=(200, 20, 350, 330))
image xingzhu_head = Transform("images/characters/xingzhu.png", crop=(230, 20, 350, 330))
image weimu_head = Transform("images/characters/weimu.png", crop=(200, 20, 350, 330))

# ============================================================
# 角色定义
# ============================================================
define narrator = Character(None, what_italic=False)

define hanze = Character("涵泽", color="#3344aa")
define linlin = Character("林霖", color="#44aa66")
define chenghui = Character("程辉", color="#dd8833")
define xingzhu = Character("星伫", color="#6688bb")
define weimu = Character("维沐", color="#77bbaa")
define president = Character("社长", color="#aa8855")

# 内心独白
define h_thought = Character("涵泽", what_size=30, what_color="#7788aacc", what_italic=True)
define c_thought = Character("程辉", what_size=30, what_color="#cc8866cc", what_italic=True)
define thought = Character(None, what_size=30, what_color="#888888cc", what_italic=True)

# ============================================================
# 手机聊天系统 — 手绘青春风格
# ============================================================
init python:
    phone_chat_msgs = [
    ]

define msg_sound = "audio/message_tone.wav"

# 素材路径
define pc_phone_frame = "gui/phone_chat/phone_frame.png"
define pc_statusbar  = "gui/phone_chat/phone_statusbar_bg.png"
define pc_titlebar   = "gui/phone_chat/phone_titlebar_bg.png"
define pc_chatbg     = "gui/phone_chat/chat_bg_paper.png"
define pc_bottombar  = "gui/phone_chat/phone_bottombar_bg.png"
define pc_bubble_o   = Frame("gui/phone_chat/bubble_other.png", 18, 14, 18, 20)
define pc_bubble_s   = Frame("gui/phone_chat/bubble_self.png", 18, 14, 18, 20)
define pc_avatar_f   = "gui/phone_chat/avatar_frame.png"
define pc_texture    = "gui/phone_chat/paper_texture.png"
define pc_icon_star  = "gui/phone_chat/icon_star.png"
define pc_icon_clock = "gui/phone_chat/icon_clock.png"
define pc_icon_music = "gui/phone_chat/icon_music.png"

# ── 手机滑入动画 ──
transform phone_enter:
    yoffset 120
    alpha 0.0
    parallel:
        easein_back 0.45 yoffset 0
    parallel:
        ease 0.3 alpha 1.0

# ── 消息气泡弹入动画（含轻微回弹） ──
transform bubble_pop_in(p_delay=0.0):
    yoffset 20
    alpha 0.0
    pause p_delay
    parallel:
        easeout_back 0.35 yoffset 0
    parallel:
        ease 0.25 alpha 1.0

transform bubble_popped:
    alpha 1.0
    yoffset 0

# ── 遮罩渐显 ──
transform overlay_fade:
    alpha 0.0
    ease 0.3 alpha 1.0

screen phone_chat():
    default shown = 0

    on "show" action SetScreenVariable("shown", 0)

    # ── 暖棕遮罩 + 暗角 ──
    add "#3d2b1fbf" at overlay_fade

    # ── 暗角四边 ──
    add Solid("#00000033", xsize=1920, ysize=120) xcenter 0.5
    add Solid("#00000033", xsize=1920, ysize=120) xcenter 0.5 yalign 1.0

    # ── 整屏点击推进消息 ──
    button:
        xfill True yfill True
        background None
        action If(
            shown >= len(phone_chat_msgs),
            Return(),
            [SetScreenVariable("shown", shown + 1), Play("sound", msg_sound)]
        )

    # ═══════════════════════════════════════
    # 📱 手机主体
    # ═══════════════════════════════════════
    fixed:
        xcenter 0.5
        ycenter 0.5
        xsize 480
        ysize 760
        at phone_enter

        # 纸纹理层
        add pc_texture

        # 手机手绘外框
        add pc_phone_frame

        # 内容层
        vbox:
            spacing 0

            # ── 状态栏 ──
            frame:
                xfill True
                background pc_statusbar
                padding (6, 8)
                hbox:
                    xfill True
                    # 左侧：星 + 时间
                    hbox:
                        spacing 6
                        add pc_icon_star size (18, 18) yalign 0.5
                        text "12:34" color "#7a5c3e" size 15 yalign 0.5
                    # 右侧：信号+电量
                    hbox:
                        spacing 4
                        text "♪" color "#8b7355" size 14 yalign 0.5
                        text "▸" color "#8b7355" size 13 yalign 0.5
                        text "▸" color "#8b7355" size 13 yalign 0.5

            # ── 标题栏 ──
            frame:
                xfill True
                background pc_titlebar
                padding (12, 10)
                hbox:
                    xfill True
                    spacing 10
                    text "<" color "#6b4d32" size 20 yalign 0.5
                    text "落日地平线" color "#5c3d2e" size 20 bold True
                    text "(5)" color "#8b7355" size 17 yalign 0.8
                    null
                    add pc_icon_star size (16, 16) yalign 0.5

            # ── 聊天消息区 ──
            frame:
                xfill True
                yfill True
                background pc_chatbg
                padding (12, 10)

                viewport:
                    yinitial 1.0
                    mousewheel True
                    draggable True
                    arrowkeys False
                    scrollbars "none"

                    vbox:
                        spacing 16
                        box_wrap False

                        # 顶部空白
                        null height 8

                        for i in range(shown):
                            $ msg = phone_chat_msgs[i]
                            $ is_new = (i == shown - 1)
                            $ is_self = (msg[0] == "涵泽")
                            $ avatar = msg[2]
                            $ name = msg[0]
                            $ text_content = msg[1]

                            hbox:
                                spacing 10
                                xfill True

                                at (bubble_pop_in(0.05*i) if is_new else bubble_popped)

                                if is_self:
                                    # 自己消息靠右
                                    null width 80

                                    vbox:
                                        spacing 6
                                        xfill True
                                        xalign 1.0

                                        # 名字右对齐
                                        text name color "#b8a088" size 14 xalign 1.0

                                        hbox:
                                            spacing 10
                                            xalign 1.0

                                            # 气泡
                                            frame:
                                                background pc_bubble_s
                                                padding (16, 12)
                                                xmaximum 290
                                                xfill False
                                                text text_content color "#3d2b1f" size 19

                                            # 头像
                                            fixed:
                                                xsize 48 ysize 48
                                                add avatar size (44, 44) xcenter 0.5 ycenter 0.5
                                                add pc_avatar_f
                                else:
                                    # 他人消息靠左
                                    vbox:
                                        spacing 6
                                        xfill True

                                        # 名字
                                        text name color "#b8a088" size 14 xoffset 2

                                        hbox:
                                            spacing 10

                                            # 头像
                                            fixed:
                                                xsize 48 ysize 48
                                                add avatar size (44, 44) xcenter 0.5 ycenter 0.5
                                                add pc_avatar_f

                                            # 气泡
                                            frame:
                                                background pc_bubble_o
                                                padding (16, 12)
                                                xmaximum 290
                                                xfill False
                                                text text_content color "#3d2b1f" size 19

                                    null width 80

                        # 继续提示
                        if shown >= len(phone_chat_msgs) and shown > 0:
                            null height 8
                            text "— 轻触继续 —" color "#c4a888" size 15 xcenter 0.5

                        # 底部留白
                        null height 12

            # ── 底部导航 ──
            frame:
                xfill True
                background pc_bottombar
                padding (6, 8)
                hbox:
                    xfill True
                    xcenter 0.5
                    spacing 80
                    # 回到顶部
                    hbox:
                        spacing 4
                        add pc_icon_star size (16, 16) yalign 0.5
                        text "✦" color "#8b7355" size 14 yalign 0.5
                    # 时间
                    hbox:
                        spacing 4
                        add pc_icon_clock size (16, 16) yalign 0.5
                        text "◷" color "#8b7355" size 14 yalign 0.5
                    # 群信息
                    hbox:
                        spacing 4
                        add pc_icon_music size (16, 16) yalign 0.5
                        text "♪" color "#8b7355" size 14 yalign 0.5

# ============================================================
# 第1话
# ============================================================

label start:
    scene black
    play music "audio/chenxi.mp3" fadein 2.0

    "镜子里的左后方是城市的东边，"

    "在春天的清晨六点零五分，太阳开始升起。一个不需要任何人说任何字的画面。"

    "橘色和金黄色的光踏着缓慢而确定的脚步。"

    scene bg_city_dawn with dissolve

    h_thought "蒙蒙亮的晨光中，他的脑袋里突然想象起一个有限的世界，一个完备、一致、可判定的世界。"

    h_thought "生命是冷硬的，没有意外、没有惊喜。在绝对具体的世界里，人们永远失去了探索未知的好奇心——既然一切皆可判定，又何必多此一举？"

    "用冷水洗了把脸，水温足以让人瞬间清醒。"

    show hanze normal at center with dissolve

    "他离开温暖的家往河滨的方向走去，耳机里放着Radiohead的专辑《OK Computer》。"

    "1997年的作品，现在听起来还是像未来的声音。"

    h_thought "像是圆周率，抽象且成立。"

    h_thought "像是一则奇怪的新闻，有人在远古遗迹中挖出了时代错误的遗物。经过放射性碳定年后，证实它有着和它制造年代并不相符的工艺技术。"

    "飘到哪了，专心看路，你正在跑步。"

    "听着节拍，天还蒙蒙亮，涵泽踏着稳定的步频前进，脑海再次飘忽。"

    h_thought "今天音乐社招新……不过竟然安排在早上七点半，这社长真是上高中上傻了。"

    "涵泽边跑边盘算：跑完大概六点半，回去拿乐器再过去学校，时间刚好。"

    h_thought "前两天听到这个消息时，他忽然想起房间角落那把小提琴。自从搬来这座城市和父母同住，已经很久没碰过了。正好借这个机会重新捡起这个爱好——不是拉给父母听，只是自己一个人，默默地。"

    hide hanze with dissolve
    scene black with dissolve

    "——"

    scene bg_school_art_building with dissolve
    play music "audio/kong_luo_yu.mp3" fadein 1.5

    "七点十分，他提前二十分钟到了学校艺术楼的空教室。"

    "说是空教室，其实是被音乐社临时征用的老琴房，门没锁，灯也没开。"

    show hanze normal at center with dissolve

    "涵泽随意找了个靠窗的角落坐下，把琴盒立在脚边没打开。重新戴上耳机，调出刚才没听完的专辑，闭上眼睛。"

    "老教室总有股旧木头和灰尘混在一起的味道。窗外的光从蓝调慢慢转向橘色，落在地板上。"

    "第二首歌结束，涵泽听到了门被悄悄推开的声音，虽然不大，但涵泽还是摘下了耳机。"

    "安静，门开后没有立刻进来，而是在门口站了一会儿，像是在确认房间里有没有人，随后再是一串很轻的脚步声。"

    hide hanze with dissolve

    "涵泽望过去："

    show linlin normal at center with dissolve

    "一只折耳萨摩耶站在那儿。"

    "白毛蓬松，刘海和尾尖挑染着青绿，背着一把半旧的木吉他。两只手搭在吉他的背带上。"

    "目光在教室里扫了一圈。视线落在涵泽身上一秒，便移开视线，像什么都没看见似的，走到教室另一头，靠着对面的墙坐下。"

    h_thought "虽然很短，但涵泽还是看清了那双眼睛——右眼青绿，左眼灰黑。"

    "他坐下后没说话，也没再看涵泽。他把吉他搁在腿上，然后开始发呆。不是那种累了之后放空的发呆——只是望着窗外，眼里的光收敛了一些。"

    "涵泽顺着他的视线看了一眼：什么都没有，就是春天的天，现在还灰蓝灰蓝的，东边飘着几道橘色的云。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    "涵泽本来没打算说话，但他发现自己没办法不去注意那只萨摩耶。"

    "说不清原因。大概是因为，他很少见到一个人这样安静地待着。不是不知道做什么的尴尬，也不是沉默的忍耐，只是一种天然的安静。"

    h_thought "涵泽想起早上跑步时脑子里那个完备的、一致的、可判定的世界，没有意外，没有惊喜。他那时候觉得那样的世界挺好的，至少不用费劲去猜下一步会发生什么。"

    h_thought "可现在看着这只萨摩耶，他忽然觉得那个世界缺了点什么。他说不上来，大概就是这种不需要理由的宁静。这种感觉像一阵风，抓不住，也不知道它下一瞬往哪吹。"
    play music "audio/yanzhiqingyu.mp3" fadein 2.0

    h_thought "正是这种「抓不住」的感觉，让涵泽控制不住地注意他。"

    h_thought "一个无法被他归类与推演的变量，闯入了他的计算范围，反复运算，却算不出结果——于是只能一遍又一遍地观察。"

    hide hanze with dissolve

    show linlin normal at right with dissolve
    show hanze normal at left with dissolve

    hanze "你来面试的？"

    "那只萨摩耶转过头来，看了他一秒，点点头。"

    linlin "嗯。"

    hanze "几点开始？"

    linlin "七点半。"

    linlin "还有十分钟。"

    hanze "你知道社长长什么样吗？"

    linlin "……不知道。"

    "涵泽看着他。他说「不知道」的时候语气很平淡，不像一个来面试的人该有的样子。好像社长来不来、面试面不面，都不太重要。他就坐在这儿，抱着吉他。"

    hanze "你不紧张？"

    linlin "有一点。"

    "不过涵泽没看出任何紧张的痕迹——没有手抖，没有抿嘴。"

    "他说「有一点」的时候，和说「不知道」时一模一样地平静。"

    h_thought "涵泽忽然觉得这个人有点意思。他好像活在另一个节奏里。所有人的时间都在往前流，一秒赶着一秒，而他的时间像水，漫到哪儿算哪儿，不急，也不停。"

    hanze "你叫什么？"

    linlin "林霖。"

    hanze "哪个霖？"

    linlin "下雨的霖。"

    hide hanze
    hide linlin with dissolve

    "窗外的光又亮了一些。橘色开始往金色转，透过窗户落在林霖的毛发上，那撮青绿的挑染在光里显得很透，像一片被阳光穿透的叶子。"

    show hanze normal at center with dissolve

    h_thought "涵泽收回目光。他弯下腰，拉开琴盒，把小提琴拿出来。不是想拉，只是觉得手里该有点什么。他捏着琴颈，拇指蹭过指板上的松香末，气味很淡，只有凑近了才闻得到。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    "林霖的耳朵动了一下。"

    linlin "小提琴？"

    "林霖看了他一眼，没再问。但他也把吉他拿起来了——没有弹，只是抱在怀里。"

    "教室里又安静下来。涵泽靠在墙上，小提琴搁在膝盖上，也没拉。两个人都不说话。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    h_thought "不知道过了多久，也许是三分钟，也许是五分钟。涵泽忽然意识到他很久没有这样安静地待过了。"

    "不是没有时间，而是他习惯了大量的思索：拆解某个逻辑难题，推演某个趋势的后续，冒出某个「预感」也会去验证。就连跑步时也通过听歌、去控制步频与配速。"

    "可在这间空教室里，和一只他不知道该怎么形容的萨摩耶待在一起，他什么都没做，也什么都没想。只有胸口一直绷着的那根弦，松了一点。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    "涵泽再次侧头看了林霖一眼。林霖还在发呆，盯着窗外的一棵树，眼睛一眨不眨。风从窗户缝挤进来，把他刘海上那撮青绿的毛发吹得晃了晃，他没动。"

    "涵泽好奇了。不是好奇那棵树哪里好看，而是好奇林霖怎么用这种方式看东西，他好像不是在看一棵树，而是在和这棵树共享一段时间。"

    "走廊尽头传来脚步声，越来越近，越来越响。"

    "林霖的耳朵先转了过去。然后他慢慢眨了眨眼，像从很深的地方浮上来，转过头看向门口。"

    hide linlin with dissolve

    "门被推开，一个抱着文件夹的男生探进半个身子。"

    president "音乐社招新？你们俩？"

    show hanze normal at center with dissolve

    "涵泽站起来，把小提琴放回琴盒里。"

    hanze "是。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    "他看了林霖一眼。林霖也站起来，把吉他背好，动作依然很慢。对上涵泽的目光时，他嘴角弯了一下——很轻，像风吹了一下就没了。"

    "那笑没什么缘由，可能只是一种纯粹的、发自身体的放松。"

    "那个问完名字就不再追问的人，没有给他任何压力。"

    "只是一起抱着乐器待在这个教室里，不需要用力的时候，林霖就会笑。"

    hide linlin with dissolve

    "一些基础的询问，几分钟简短的展示，简单的一套流程下来，社长便让他们二人下周来参加排练。"

    scene bg_school_gate with dissolve
    play music "audio/banboyangguang.mp3" fadein 2.0

    show hanze normal at center with dissolve

    "涵泽提着琴盒走出校门，面试时间很短，现在太阳还未升高。"

    "走了几步，涵泽忽地抬头看了一眼天空，还是那个样子，只有几朵云飘在一边，没怎么动。"

    h_thought "他想起刚刚第一次见面的林霖。"

    "这样和这个世界相处，这样一个人安静的待着，会是什么感觉？"

    "他收回目光，将琴盒换了一只手提着。"

    h_thought "下星期的排练，涵泽发现自己有些期待。"

    hide hanze with dissolve
    scene black with dissolve

    "第1话·完"

# ============================================================
# 第2话
# ============================================================

label chapter2:
    scene black
    play music "audio/kong_luo_yu.mp3" fadein 2.0

    scene bg_classroom_window with dissolve

    "窗外的雨下得毫无征兆。程辉转着笔，盯着靠窗那个位置。"

    show linlin normal at center with dissolve

    "林霖坐在那儿，侧脸朝着窗外，青绿色的刘海遮住半边眉骨，粉笔灰在光柱里浮动，有几粒落在他蓬松的白毛上。他大概又在发呆，手指无意识地在桌沿敲着，那是吉他指法，G和弦到C和弦的转换。程辉看了两年，闭着眼都能认出来。"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    c_thought "高中的第一天走进教室，看见林霖坐在靠窗的位置，程辉就知道，命运大概是觉得自己太好笑了，非要给他加一场加时赛。"

    "其实初中的时候，程辉还没有学会像现在这样——学会把那些偏执和极端藏进斯文开朗的皮囊底下。那时候他刚从那件事里走出来没多久——或者说，他以为。他每天挂着笑脸和每个人打招呼、帮老师搬作业、给同学讲题，像一个完美的、无害的正常人。"

    c_thought "但那张皮囊穿久了会累，累的时候他就会坐在教室最后一排，把自己隔绝在观察者的位置上，在阴影里冷眼旁观。"

    c_thought "他一直在观察林霖。"

    "林霖和其他人不一样，他的好不是可以拆解的、有目的的。林霖不照亮东西，他本身就是光源。而程辉站在光源的范围外，被那温度灼得不敢上前。"

    hide chenghui with dissolve
    scene black with dissolve

    "——"

    scene bg_school_hallway with dissolve

    show chenghui normal at center with dissolve

    play music "audio/chenfengdelaoxiangce.mp3" fadein 2.0
    c_thought "可程辉永远记得初一开学的第一天。那时候没有人主动和他说话，一整个上午都没有。他坐在教室的最后一排，像一块被遗忘在角落的石头。午休数蝉鸣数到第四十七声的时候，有人拍了拍他的肩膀。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    play music "audio/yongyuandeshunjian.mp3" fadein 2.0
    "一双一青绿一灰黑的异瞳看着他，怀里抱着一把半旧的木吉他，歪着头问他。"

    linlin "你觉得这把吉他是什么颜色的？"

    "程辉愣愣地回答「原木色」。林霖便在他旁边坐下来，告诉他原木色和棕色不一样，原木色里面有一点黄，像太阳晒过的木头。"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    c_thought "那是程辉第一次被主动搭话，也是被林霖从角落里「捞」出来的开始。"

    "后来他们走得很近，那些独属于他们的亲密瞬间，程辉从来都忘不掉。下雨天共撑一把伞，林霖会把大半伞面都偏向他，自己半边肩膀被雨水打湿也不在意；傍晚放学后绕远路走在夕阳里，安安静静听林霖哼着不成调的曲子；冬日里不由分说握住他的手，把暖意一点点传过去；在为了赶作业熬夜画画没吃晚饭时，林霖会默默带上温热的面包和牛奶，放在他的画桌前。"

    c_thought "程辉敏感又念旧，他用这些细碎、珍贵的回忆，在脑子里建了一座紧闭的城，把林霖小心翼翼放进去，不肯轻易放下，也不肯轻易遗忘。"

    "可在大肆收藏这些温暖的同时，程辉的另一半灵魂却清醒得近乎自虐。他冷眼发现，林霖对所有人都那样——温和，像一团蓬松柔软的棉花。林霖帮人捡掉在地上的笔，不会抬头看对方是谁；给没吃早饭的同桌掰一半面包，扭头就忘了；在走廊里对不认识的同学笑，那个笑和对程辉笑没有任何区别。"

    c_thought "林霖的友善没有目的，他是这个可以被逻辑完全解释的系统里，唯一的变量。"

    play music "audio/panghuangdexuhuanhuiyi.mp3" fadein 2.0
    c_thought "这个认知让程辉很难受，他绝望地意识到，林霖对他的意义，和林霖对自己的意义，不在同一个量级上。他把林霖从所有人里单拎了出来，放在了所有逻辑和所有的偏执之上；而自己，不过是林霖「热爱世界」的庞大队伍里，面目模糊的其中一个。"

    c_thought "「我想保护你。」"

    "这是程辉在自己脑子里写过无数次的对白，在无人可见的地方反复修改措辞，从来没有说出口过。他把所有说不出口的东西都翻译成了责任和守护，因为只有这样才能让它变得可以被解释、不那么烫手。"

    c_thought "但他心里更清楚，林霖活在爱里，永远塌不了，真正需要用这光芒来确认自己不算太糟的人，是他自己。"

    hide chenghui with dissolve
    scene black with dissolve

    "——"

    scene bg_classroom_window with dissolve

    "下课铃响的时候，林霖从座位上站起来，背上那把原木色的吉他往外走。"

    show linlin normal at center with dissolve

    linlin "程辉，下节课是美术，一起走吗？"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    chenghui "好。"

    "程辉站起来，把笔记本合上。"

    hide chenghui with dissolve

    show linlin normal at right with dissolve
    show chenghui normal at left with dissolve

    "他们一起走过走廊，林霖走在前面半步，程辉落后半步，保持着触手可及却又遥远的距离。"

    hide linlin
    hide chenghui with dissolve

    scene bg_school_art_building with dissolve

    show linlin normal at center with dissolve

    "走进美术教室，林霖找了个靠窗的位置坐下。"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    "程辉坐在他斜后方，打开笔记本，开始画窗外的雨、模糊的背影和那把吉他。"

    c_thought "画完了，他盯着那张画看了几秒钟，然后在右下角写下一行小得几乎看不见、充满疲惫的字：「对不起，我好累。」"
    play music "audio/shizhenhuiyi.mp3" fadein 2.0

    hide chenghui with dissolve
    scene black with dissolve

    "几天后的一个午休时间——"

    scene bg_school_hallway with dissolve

    "阳光斜进走廊，切出明暗的两半。程辉抱着画板从画室出来，指尖还沾着一点未擦净的炭笔灰，轻快的脚步声回荡在走廊。"
    play music "audio/guiyinghuilang.mp3" fadein 1.5

    show chenghui normal at center with dissolve

    c_thought "他听出了其中一个声音是林霖的。"

    "脚步不自觉地慢了半拍。"

    hide chenghui with dissolve

    show linlin normal at right with dissolve
    show hanze normal at left with dissolve

    "林霖正靠着走廊的窗台，吉他背在身后，整个人歪向旁边那只边牧的方向，笑得耳朵都在轻轻发抖，连耳尖都泛着浅淡的粉。林霖说了什么，程辉没听清，只看见涵泽听完也笑了——肩膀轻轻一耸的那种，手随意插在裤兜里，深蓝色的眼眸微微眯起，带着几分慵懒的温柔。"

    hide linlin
    hide hanze with dissolve

    show chenghui normal at center with dissolve

    c_thought "程辉站在阴影与光亮的交界处，画板的边缘紧紧抵着胸口。他看着他们，那层开朗完美的皮囊之下，心脏再次泛起那种肋骨发疼的膨胀感。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    linlin "小程！"

    "林霖一眼就发现了站在拐角处的他，那双漂亮的异色眼睛瞬间亮了起来，像落进了细碎的阳光，抬手朝他用力招了招手。"

    hide linlin with dissolve

    show chenghui normal at left with dissolve
    show hanze normal at center with dissolve

    "涵泽也顺着林霖的目光看了过来，目光在他身上停了一瞬，轻轻点了点头。"

    hide hanze
    hide chenghui with dissolve

    show chenghui normal at center with dissolve

    c_thought "程辉深深吸了一口气，将那些阴暗的、审视的目光妥帖地藏好，从拐角后面慢慢走了出来。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    linlin "刚从画室出来吗？"

    "林霖笑着开口，语气依旧是熟悉的温和。"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    chenghui "嗯。"

    "程辉低声应道，抱着画板的手不自觉紧了紧。"

    hide chenghui with dissolve

    show linlin normal at left with dissolve
    show hanze normal at right with dissolve

    linlin "那正好，给你介绍一下我的新朋友。"

    "林霖自然地侧了侧身，朝身旁的涵泽偏了偏头，语气带着几分熟稔。"

    linlin "这位是涵泽，和我一样是音乐社团的，学小提琴，上周刚认识的。"

    hide hanze
    hide linlin with dissolve

    show linlin normal at left with dissolve
    show chenghui normal at right with dissolve

    linlin "程辉，我初中就认识的好朋友，画画特别厉害哦。"

    hide linlin
    hide chenghui with dissolve

    show hanze normal at center with dissolve

    "涵泽再次点了一下头，原本淡漠的脸上多了一丝浅淡的笑意，嘴角微微上扬。"

    hanze "林霖提过你。"

    hide hanze with dissolve

    show chenghui normal at center with dissolve

    "程辉的耳朵不自觉动了一下，心底莫名泛起一丝期待。"

    chenghui "提过我什么？"

    hide chenghui with dissolve

    show hanze normal at center with dissolve

    hanze "说你画画很好看。"

    hide hanze with dissolve

    show chenghui normal at center with dissolve

    "程辉下意识看了林霖一眼。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    "林霖正低头摆弄吉他背带的卡扣，耳朵却微微朝他的方向转了转。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    "涵泽没再追问。"

    hide hanze with dissolve

    "走廊的铃声响了，下午第一节课还有五分钟。"

    show linlin normal at center with dissolve

    linlin "晚上我们在音乐社排练，你来不来？"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    chenghui "我又不是社团的。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    linlin "来看嘛。"

    "林霖笑了一下，眼睛弯成两道月牙。"

    linlin "涵泽这周跟我一起弄了首曲子，你帮我们听听。"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    "程辉看着他笑，胸口那个地方像被什么东西轻轻拨了一下。"

    c_thought "他忽然更加清醒地意识到一件事——林霖交朋友的速度，比他想象的要快。快到他还来不及反应，一个新的名字就已经出现在了林霖每天会提起的名单里。而他的名字，在这张名单上的位置，是不是正在从「最好的朋友」变成「其中之一」呢？或者在他的世界里，自己从来就不是特殊的那个……"

    "他极其讨厌这种无法用逻辑推导、充满不确定的感觉。"

    chenghui "行，晚上我去。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    "林霖的眼睛又亮了一下。"

    hide linlin with dissolve
    scene black with dissolve

    "——"

    scene bg_rehearsal_room with dissolve

    play music "audio/mei.mp3" fadein 2.0
    "放学后，程辉背着画板去了音乐社的排练厅。门半开着，有声音从里面流出来。"

    show chenghui normal at center with dissolve

    c_thought "不是一个人在弹，是两把乐器在对话——一把吉他，一把小提琴。"

    "吉他先起了个头，几个温和的和弦铺在那里，像打了一层底。小提琴随后加进来，轻轻落在吉他的和弦上面。"

    "程辉站在门口听了几秒，没有进去。"

    c_thought "他听出来了。这是林霖从初中开始就在自己慢慢完善的那首曲子。他听过很多个版本——琴行里断断续续的初稿，空教室里反复修改的二稿，在面前弹给程辉听的三稿。每一次都不同，都会更加完整。"

    c_thought "但这一次完全不一样，这一次多了一把小提琴。"

    c_thought "那把琴没有在抢主旋律，也没有在给吉他伴奏。它在和吉他说话，一问一答，话不多，但每一句都接得上。"

    c_thought "那种不需要互相迁就的默契，像一根尖锐的针，隐秘地扎进他用回忆筑起的城墙里。"

    hide chenghui with dissolve

    "程辉推门进去。"

    show linlin normal at left with dissolve
    show hanze normal at right with dissolve

    "林霖坐在靠窗的位置，吉他搁在腿上，正低头看谱。涵泽站在他旁边，手里握着小提琴，琴弓搭在弦上，保持着刚收尾的姿势。"

    "两个人同时抬头看向门口。"

    hide linlin
    hide hanze with dissolve

    show chenghui normal at center with dissolve

    show linlin normal at left with dissolve

    linlin "来了？快来快来，正好卡住了。"

    hide linlin
    hide chenghui with dissolve

    "程辉走过去，把画板靠在墙角，在他们对面的椅子上坐下来。"

    show linlin normal at center with dissolve

    linlin "这里。"

    "林霖指了指谱子上的一小节，手指在琴弦上弹了一遍，然后在一个和弦那里停了一下。"

    linlin "这里转不过去，怎么接都别扭。"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    "程辉看了看谱子，又看了看林霖。他不懂作曲，不懂和声，他只是一个画画的。但他有一座用极尽病态的专注和记忆建起的城，他清晰地记得林霖在他面前弹奏的每一个细节、每一个温度、每一个瞬间。"

    chenghui "你刚才指的那个地方……"

    "程辉指了一下吉他上。"

    chenghui "之前弹给我的时候，你按了那个地方，过渡好像顺一点。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    "林霖愣了一下，低头又弹了几遍。第三遍的时候，他的手指在过渡的地方自然地滑了一下，按了一个他没写在谱子上的和弦。那个和弦一出来，后面的旋律就像被推了一把，稳稳地顺了下去。"

    show hanze normal at right with dissolve

    hanze "就这个。"

    hide hanze with dissolve

    linlin "对！就是这个！"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    "林霖转头看向程辉，笑得眼睛弯成月牙。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    linlin "你怎么听出来的？"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    chenghui "你在我面前弹过很多遍。"
    play music "audio/yanzhiqingyu.mp3" fadein 2.0

    chenghui "有一次按了那个地方最好听。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    "林霖又笑了一下，低头把那个和弦记在谱子上。"

    show hanze normal at right with dissolve

    "涵泽在旁边看了程辉一眼，没说话，但嘴角弯了一个很小的弧度。"

    hide hanze
    hide linlin with dissolve

    show chenghui normal at center with dissolve

    "程辉把画板打开，拿起炭笔。"

    "他开始画。画林霖低着头记谱的样子，画他耳朵微微转动的样子，画他笑起来眼睛弯成月牙的样子。画着画着，他又把涵泽加进去了——淡淡的几笔，落在林霖的身侧，像一道不怎么起眼的影子。"

    c_thought "他不确定自己为什么要把涵泽画进去。也许是因为，在这间排练厅里，涵泽确实在那里。在林霖的左边，在旋律的空隙里，在那些程辉听不懂的和声进行中。"

    hide chenghui with dissolve

    show linlin normal at left with dissolve
    show hanze normal at right with dissolve

    "林霖和涵泽又合奏了几遍。每一次结束，两个人都会停下来讨论几句——这里太快了，那里太慢了，这个地方的力度再轻一点。他们说的话程辉大半听不懂，但他听得出来，他们的声音里有一种不需要互相迁就的默契。"

    hide linlin
    hide hanze with dissolve

    show chenghui normal at center with dissolve

    c_thought "那种默契让程辉的笔顿了一下。"

    c_thought "他在纸上画了一道不该存在的线，拿橡皮擦掉了。重新画的时候，他把涵泽画得更淡了。淡到几乎看不见，只有林霖一个人，抱着吉他，低着头，安安静静地坐在光里。"

    c_thought "但他知道那不是真的。涵泽就在那里，擦不掉。就像林霖身边永远会源源不断出现那些可以与他并肩的「新朋友」，那是他用逻辑无法阻止的世界。"

    hide chenghui with dissolve

    "排练结束的时候，天已经黑了。林霖把吉他装进琴盒。"

    show linlin normal at center with dissolve

    linlin "你画了我们！"

    "林霖的眼睛亮了，凑过来仔细看了看。"

    linlin "这张好好看……能不能拍给我？"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    chenghui "还没画完。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    linlin "画完了给我看看。"

    "林霖拍了拍他的肩膀，背起琴盒往外走，走到门口又回头。"

    linlin "对了，刚才那个过渡，你帮了大忙。谢谢。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    "涵泽跟在林霖身后，经过程辉身边的时候停了一下。他看了一眼程辉的画板，又看了一眼程辉，低声说了一句。"

    hanze "画得很好。"

    hide hanze with dissolve

    show linlin normal at right with dissolve
    show hanze normal at left with dissolve

    "然后两个人一起走了。"

    hide linlin
    hide hanze with dissolve

    show chenghui normal at center with dissolve

    "程辉站在原地，手里捏着炭笔，看着他们的背影消失在走廊尽头的黑暗里。"

    "他低头看了一眼画纸。林霖坐在光里，涵泽的影子落在他身侧，淡得几乎看不见。"

    "程辉把画板合上，背起来，走出了排练厅。"

    c_thought "他想，或许他要把涵泽画深一点。因为至少，他不是在画一个假的东西。"

    "可盯着那幅画最终定格的线条，程辉握着炭笔的手指微微发白。最终，他缓缓在画纸最不起眼的右下角，用极小的、几乎要融进炭黑阴影里的字迹，静静写下了一行字："

    play music "audio/bowumishi.mp3" fadein 2.0
    c_thought "「对不起，我好累。」"

    hide chenghui with dissolve
    scene black with dissolve

    "第2话·完"

# ============================================================
# 第3话
# ============================================================

label chapter3:
    scene black
    play music "audio/fuyouderichang.mp3" fadein 2.0

    scene bg_school_art_building with dissolve

    show hanze normal at center with dissolve

    "去音乐社的频率从每周一次变成了每周三次。涵泽也不清楚是从什么时候开始的。"

    "也许是某次排练结束，林霖说「明天还想再练练那段」，他回了句「行」。"

    h_thought "两条溪流，不知不觉汇到了一起。"

    play music "audio/hefengchuifu.mp3" fadein 2.0
    h_thought "涵泽发现自己开始注意一些以前不会注意的事情。比如林霖调音的时候会先调A弦，然后从A弦出发去调其他弦，像在搭建一座听力上的房子。比如他弹错的时候耳朵会往后压一下，像做错了事一样。"

    h_thought "这些细节似乎好像没有任何用途。但它们就是落进了他的脑子，扎了根。"

    h_thought "涵泽用他一贯的方式处理这件事——就是不处理。他把这些观察归档，放在某个不起眼的文件夹里，不上锁，也不打开。"

    "涵泽上课的时候偶尔想林霖写的那首曲子的和声走向。跑步的时候耳机里放着别的歌，脑子里却是林霖弹琴时低头的样子。他告诉自己这只是因为音乐社的排练占用了太多脑容量，很快会过去。"

    hide hanze with dissolve

    play music "audio/wusanyunkai.mp3" fadein 2.0
    "周四下午的排练，林霖来得晚。"

    show linlin normal at center with dissolve

    "推门进来的时候，涵泽已经拉完了一首练习曲，正在松弓毛。林霖的鼻尖上有一点灰，左耳的折耳比平时垂得更低，整个人看起来像被什么东西压过。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "怎么了？"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    "林霖坐在椅子上，放下吉他，手搭上琴弦又松开。"

    linlin "没什么。中午没睡好。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    "涵泽没追问。他注意到林霖今天没有先调音，而是抱着吉他发了好一会儿呆。窗外的天灰灰的，像要下雨又没下。林霖的目光落在窗玻璃上，但焦点在很远的地方。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "涵，你知道吗……有时候我会想一些完全没有意义的事情。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "比如？"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "比如今天中午我在想，如果我把吉他的六根弦全部调成同一个音，弹出来的会是什么声音。"

    "林霖的语气里带着一点自己也觉得好笑的东西。"

    linlin "然后我就真的调了。弹了一下，特别难听。就又一根一根调回来了。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "然后呢？"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    play music "audio/qingsongyuyuedeshulinzi.mp3" fadein 2.0
    linlin "然后我想，我为什么要花二十分钟去做一件明知道会很难听的事。"

    "林霖的手指在琴弦上滑了一下。"

    linlin "想了很久，没想明白。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    play music "audio/yanzhiqingyu.mp3" fadein 2.0
    hanze "因为你想。"

    hanze "知道答案和猜答案是两回事。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "你说话的方式和我认识的所有人都不一样。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "哪里不一样？"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "你不评价。你只是……把东西放在那里。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "因为大部分评价没有意义。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "你这个人真的很奇怪。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "嗯。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "奇怪得让人很放松。"

    hide linlin with dissolve

    scene bg_school_gate with dissolve
    play music "audio/chenfengdelaoxiangce.mp3" fadein 2.0

    "排练结束后，两人一起走出艺术楼。天灰蒙蒙的，空气里有一股潮湿的味道，像要下雨。"

    show linlin normal at right with dissolve
    show hanze normal at left with dissolve

    "走到校门口的时候，林霖忽然停下来。顺着视线看过去——"

    hide linlin
    hide hanze with dissolve

    show chenghui normal at center with dissolve

    "校门口的路灯下站着一个身影。混血狼，蓝色冲锋衣，棕色牛仔裤，手里拿着一个画筒，靠在灯柱上，看起来等了一段时间了。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    linlin "小程！你怎么在这？不是说今晚不排练吗？"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    chenghui "我知道。"

    "程辉的声音不大，目光在林霖脸上停了一下，又移到涵泽脸上，很快又收回来。"

    chenghui "我画了一幅画，想给你看看。"

    hide chenghui with dissolve

    "他把画筒打开，抽出一张卷着的画纸。展开后是一幅水彩——画的是排练厅的窗台，阳光从窗户漏进来，落在一把搁在椅子上的吉他上。吉他的细节画得很细，琴弦的反光、木质纹路、甚至琴头那个小小的磕痕，都在。"

    show hanze normal at center with dissolve

    h_thought "涵泽认出来了，那是林霖的吉他。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "哇！这是我的琴？！你什么时候画的？"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    chenghui "上周。你们排练的时候。"

    "程辉看了涵泽一眼，补了一句。"

    chenghui "那次我在旁边画画。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    linlin "这个光线好漂亮……你怎么画出来的？我那天都没注意到窗台上的光这么好看。"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    chenghui "你那时候在看谱子。"

    "程辉的语气很平淡，但嘴角有一个很小的弧度。"

    hide chenghui with dissolve

    show hanze normal at center with dissolve

    "涵泽站在一旁，没有说话。他看着程辉递给林霖画的时候，手指很轻的捏着画纸边缘。林霖接过画的时候，指尖和程辉的指尖碰了一下，两个人都没有缩回去。他们两个凑在一起看画的样子，距离很近，程辉的刘海快要碰到林霖的耳朵。"

    h_thought "这些细节也落进了涵泽的脑子里。他没有把它们归档。他只是看着，像一个旁观者在看一场与自己无关的展览。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "谢谢。我回去找个画框挂起来。"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    "程辉嗯了一声，又看了一眼涵泽。"

    hide chenghui with dissolve

    show hanze normal at right with dissolve
    show chenghui normal at left with dissolve

    "两人对上目光，互相点了一下头。没有语言，没有敌意，也不是友善，像是一种确认，确认对方的存在，也确认对方也在看。"

    hide hanze
    hide chenghui with dissolve

    scene bg_street_evening with dissolve
    play music "audio/xingzoudeqianbao.mp3" fadein 2.0

    show linlin normal at center with dissolve
    show hanze normal at left with dissolve
    show chenghui normal at right with dissolve

    "三个人一起走出校门。林霖走在中间，一边走一边说社长提议组乐队的事。"

    hide linlin
    hide hanze
    hide chenghui with dissolve

    show linlin normal at center with dissolve

    linlin "社长说音乐节快到了，每个社团最少出两个节目。他问我们要不要自己组个乐队上台。"

    "林霖的语气带着一点兴奋，尾巴在身后轻轻晃着。"

    linlin "我觉得可以试试。涵泽，你觉得呢？"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "可以。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "小程，你来不来？你不是也会弹琴吗？正好我们差一个人哦。"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    chenghui "我不是音乐社的。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    linlin "谁管那个。乐队又不看社团。你来吧，我们三个人正好。"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    "程辉沉默了几秒。"

    "在想什么，涵泽不得而知。但涵泽注意到程辉的手在口袋里攥了一下，又松开了。"

    chenghui "行。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    linlin "那我们明天就可以开始排练！对了，名字呢？乐队要有个名字吧。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "回去想。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "那你回去想，小程回去也想，我也回去想。明天带三个名字来，选一个。"

    "林霖的语气像是在宣布一件很重要的事情，步伐也变快了，整个人都变得轻快起来。"

    hide linlin with dissolve

    show linlin normal at center with dissolve
    show hanze normal at left with dissolve
    show chenghui normal at right with dissolve

    "走到岔路口，程辉往左，林霖和涵泽往右。程辉朝他们挥了挥手，转身走了。"

    hide chenghui with dissolve

    show hanze normal at left with dissolve

    "他的背影在路灯下被拉得很长，蓝色冲锋衣的颜色在夜色里变得很深，像一片暗色的海。"

    h_thought "虽然是深色的颜色，但涵泽还是移开目光，他觉得路灯有点刺眼。"

    hanze "程辉今天等了很久。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "啊，这你怎么知道的？"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "他依靠在灯柱上的姿势，是身体站立超过一段时间后下意识做出的。画筒的盖子也没有盖紧，说明他出来的时候很急，可能怕你走了。他看到你的时候，耳朵动的方向是先朝你再朝我，说明他想确认你在不在，然后确认我在不在。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "你观察得真仔细，还有你的这句话真长，第一次听见你讲这么长诶。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "习惯观察了。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "不是习惯。你只是什么都在看。而且什么都在想。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    "涵泽没有否认。"

    "他们又走了一段路。街边的梧桐树被风吹得沙沙响，地上的影子也碎成一片一片的，可能很快要下雨了。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "涵泽。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "嗯？"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "你为什么会来音乐社？"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "因为想重新捡起小提琴。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "就这样？"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "就这样。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    "林霖看了他一眼，那种目光不是不信，只是觉得这个答案太简单了。"

    "不过他也没有追问，时间会给出更多的信息。"

    linlin "我来音乐社，也差不多，只是因为我喜欢。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    "涵泽没有说话，但放慢了脚步，让两个人的肩膀几乎平齐。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "只是因为我喜欢。"

    "林霖又说了一遍，像在确认什么。"

    linlin "听起来很普通吧？"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "不普通。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    "林霖偏头看他，等他继续。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "能说「只是喜欢」的人，很少。大部分人都要找个理由。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "你讲话真的……每次都让我想一下。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "想什么？"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "想你说的对不对，然后就发现，好像都是对的。"

    hide linlin with dissolve

    scene bg_sunset_sky with dissolve
    play music "audio/lingzhige.mp3" fadein 2.0

    show linlin normal at center with dissolve

    linlin "你说日落地平线这个名字怎么样？"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "还行。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "那明天我就投它。"

    "林霖笑了一下，脚步轻快了几分。"

    scene bg_street_evening with dissolve
    play music "audio/anxiang.mp3" fadein 2.0

    show linlin normal at center with dissolve

    "到了岔路口，林霖停下，路灯从他的背后打过来，把他的轮廓镀上一层暖黄色的光，毛发的边缘变得毛茸茸的。"

    linlin "明天见咯。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "明天见。"

    "独自回家的路上，涵泽脑子里还在转着林霖刚才的问题——你为什么会来音乐社？他给了答案，但他知道那个答案不完整。只是另一个部分的答案是什么，他自己也还没想清楚。"

    h_thought "或许也不需要想清楚。有些东西，可能真的不需要理由，只是地势到了，自然就流过去了。"

    "涵泽加快脚步，走进了夜色里。"

    "路灯下，他的影子也被拉得很长很长。"

    hide hanze with dissolve
    scene black with dissolve

    "第3话·完"

# ============================================================
# 第4话
# ============================================================

label chapter4:
    scene black
    play music "audio/anxiang.mp3" fadein 2.0

    scene bg_rehearsal_room_evening with dissolve

    "乐队名字是在线上定下来的。"

    show hanze normal at center with dissolve

    hanze "落日地平线。"

    hide hanze with dissolve

    "没有解释，没有理由。林霖秒回了一个「好听」，过了一会又蹦出一个「好酷」。程辉隔了两分钟回了一个「好」。没有投票，没有讨论，乐队名字就这么定了。"

    show linlin normal at center with dissolve

    linlin "那这两天我们磨合一下，周六下午第一次正式排练完整的曲子！怎么样怎么样？还有要不要邀请朋友来看看？我们正式第一次合作的效果诶。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "可以。"

    hide hanze with dissolve

    show chenghui normal at center with dissolve

    chenghui "行。"

    hide chenghui with dissolve
    scene black with dissolve

    "——"

    scene bg_rehearsal_room with dissolve

    play music "audio/xingzoudeqianbao.mp3" fadein 2.0
    "周六下午，排练厅的门半开着。"

    show linlin normal at center with dissolve

    "涵泽到的时候，林霖已经在调音了。吉他搁在腿上，嘴里哼着那首写了很久的曲子的旋律。"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    "程辉坐在角落的折叠椅上，面前架着借来的电子琴，手指在琴键上轻轻点着，像在提前熟悉手感。"

    hide chenghui with dissolve

    show linlin normal at center with dissolve

    linlin "社长把钥匙给我了，以后周末我们也能用了。"

    "林霖抬头看了涵泽一眼，笑了一下。"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "他们什么时候到？"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "快了。维沐说在路上了。星伫呢？"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "也快了。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    "林霖低头拨了一个和弦。"

    linlin "我和维沐之前是网上认识聊天的，后面有一次在学校，看到了那标志性的薄荷叶，就断定是他了。嗯话说星伫你什么时候认识的？"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "初中，晨跑的时候。"

    hanze "晨跑经常遇到他，他跑起来很轻，像不会发出声音一样。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "那你怎么跟他搭上话的？"

    hide linlin with dissolve

    show hanze normal at center with dissolve

    hanze "下雨天。他没带伞。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    "林霖等了两秒，见涵泽没有继续说的意思，就没有再问。"

    "走廊尽头传来脚步声。很轻，但不止一个人。"

    hide linlin with dissolve

    "门被推开的时候，维沐站在前面，星伫站在后面半步远的地方，像两道不同方向吹来的风恰好同时到了同一个路口。两人相互对视了一眼，都没有讲话。"

    show weimu normal at center with dissolve

    "维沐穿着件浅灰蓝色的外套，头上的薄荷发卡在光里闪了一下。他站在门口，眼睛扫了一圈排练厅，最后落在林霖身上。"

    hide weimu with dissolve

    show linlin normal at center with dissolve

    linlin "你来了！"

    hide linlin with dissolve

    show weimu normal at center with dissolve

    "维沐点了点头，从背包里掏出那个画本。封面的边角已经有点卷了，看得出来用了很久。他没有马上坐下，而是站在一旁，目光从林霖的吉他移到涵泽的小提琴，又移到程辉的键盘，像在认人，又像在认这些乐器放在一起会发出什么样的声音。"

    hide weimu with dissolve

    show xingzhu normal at center with dissolve

    "星伫跟在他身后进来，朝涵泽点了一下头，没说话，走到舞台前方的椅子坐下。他穿着深色的运动外套，双手插在口袋里，看起来像是随时会走，但他的耳朵已经朝排练厅中央的方向转了过去。"

    hide xingzhu with dissolve

    show hanze normal at center with dissolve

    hanze "既然都到齐了，那就开始吧。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    linlin "落日地平线，第一次。"

    "他笑了一下。"

    linlin "这句话说出来好正式。"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    "程辉的嘴角动了一下，把手搭上琴键。"

    hide chenghui with dissolve

    show linlin normal at left with dissolve
    show hanze normal at right with dissolve

    play music "audio/wenroudehuanxiangxiang.mp3" fadein 2.0
    "吉他先起。"

    "那几个温和的和弦从林霖的指尖铺出来，不是很快，但很稳，像落日之前最后一层光铺在海面上，不急不躁。"

    "涵泽的小提琴在第二段加进来，轻轻落在吉他的和弦上面，像光落在水面上。两个人的声音叠在一起，波涛粼粼。"

    show chenghui normal at center with dissolve

    "程辉的键盘等了四小节。他听了一段，然后在副歌进来的前一个拍子轻轻推进……"

    hide linlin
    hide hanze
    hide chenghui with dissolve

    show weimu normal at center with dissolve

    play music "audio/kong_luo_yu.mp3" fadein 2.0
    "维沐在墙角的椅子上坐下来，翻开画本，铅笔搭上去，但没有动。"

    "他闭上了眼睛，不是不想画。是在听。"

    "他听出来了。那首曲子不是在讲故事，是在说一种感觉——天慢慢变暗，你知道太阳还会升起来，但此刻它就是在落下去，你留不住它，也不想留。"

    "那种感觉被他听进了胸口，他说不上来那是什么，但他的眼眶先于他的理解开始发酸。"

    "他没有擦。让那股酸意在眼睛里漫着，没有落下来。"

    hide weimu with dissolve

    show xingzhu normal at center with dissolve

    "星伫坐在前方，同样闭着眼睛。"

    "他不确定自己听懂了多少。但他听见了林霖弹吉他的时候，有一个音比其他的都轻一点，涵泽拉琴的时候，琴弓拉上去的速度比拉下来慢一些，程辉按琴键的声音，很干脆，像石子落进水里，咚的一声，然后就没有了。"

    hide xingzhu with dissolve

    show linlin normal at left with dissolve
    show hanze normal at right with dissolve
    show chenghui normal at center with dissolve

    "曲子结束的时候，排练厅安静了几秒。最后一个音的尾巴有没有完全散掉。琴弓悬在一寸的位置没有放下。手指搭在最后一个琴键上没有拿开。"

    hide linlin
    hide hanze
    hide chenghui with dissolve

    show weimu normal at center with dissolve

    "维沐睁开眼睛。他的眼眶是红的，但没有泪。他把铅笔重新搭上纸面，开始画。很长的地平线，上下皆空，只有中间有一条很细很细的橙色。"

    hide weimu with dissolve

    show xingzhu normal at center with dissolve

    "星伫睁开眼睛，看了涵泽一眼。他没有说话，但他的手从口袋里拿了出来。"

    hide xingzhu with dissolve

    show linlin normal at center with dissolve

    linlin "怎么样？"

    "他的语气有一点紧张，耳朵微微往后压着。"

    hide linlin with dissolve

    show weimu normal at center with dissolve

    weimu "哼不戳呢。"

    hide weimu with dissolve

    show linlin normal at center with dissolve

    linlin "对。就是那个感觉。"

    hide linlin with dissolve

    show xingzhu normal at center with dissolve

    play music "audio/yongyuandeshunjian.mp3" fadein 2.0
    "星伫沉默了一会，开口。"

    xingzhu "你……有一段写的时候，在……在想一个人……"

    hide xingzhu with dissolve

    "他不是猜的，是音符之间的空隙里听出来的——那些被声音包围着的沉默，像话没说完就停下来的句子，他认得那种沉默。"

    show linlin normal at center with dissolve

    "林霖愣了一下，微微点了点头，没有回应。"

    hide linlin with dissolve

    show chenghui normal at center with dissolve

    chenghui "再来一遍。"

    hide chenghui with dissolve

    "没有人反对。"

    show linlin normal at left with dissolve
    show hanze normal at right with dissolve
    show chenghui normal at center with dissolve

    play music "audio/fuyouderichang.mp3" fadein 2.0
    "第二遍，第三遍，第四遍，演奏变得越来越松弛。偶尔有人在副歌或某个小段插入几个小变化，每一次的演奏都有不同的效果。"

    "结束的时候，天已经开始暗了。"

    hide linlin
    hide hanze
    hide chenghui with dissolve

    show weimu normal at center with dissolve

    play music "audio/wusanyunkai.mp3" fadein 2.0
    weimu "下刺……还嫩来吗？"

    hide weimu with dissolve

    show linlin normal at center with dissolve

    linlin "当然。"

    hide linlin with dissolve

    show xingzhu normal at center with dissolve

    play music "audio/gaolingzhihua.mp3" fadein 2.0
    "星伫起身，走到涵泽旁边。"

    "涵泽看着他。"

    hide xingzhu with dissolve

    show hanze normal at right with dissolve
    show xingzhu normal at left with dissolve

    xingzhu "吉他在……在变化，滑下去的时候。琴弓……抬了，你……你没有拉。"

    hide xingzhu with dissolve

    show hanze normal at center with dissolve

    hanze "你听到了？"

    hide hanze with dissolve

    show xingzhu normal at center with dissolve

    "星伫没有回答。他看了涵泽一眼，转身走了。走到门口的时候，他没有回头，但抬起手，朝身后摆了一下。"

    xingzhu "下次继续……继续一起跑步。"

    hide xingzhu with dissolve

    show hanze normal at center with dissolve

    "涵泽看着他的背影消失在走廊里，然后把小提琴放进琴盒。"

    hanze "走了。"

    hide hanze with dissolve

    show linlin normal at center with dissolve

    "林霖嗯了一声，开始收吉他。程辉已经在绕键盘的线了。"

    "排练厅里安静下来。林霖把琴盒背好，拍了拍程辉的肩膀。"

    linlin "走吧，一起。"

    hide linlin with dissolve

    scene bg_school_gate_sunset with dissolve
    play music "audio/chenxi.mp3" fadein 2.0

    show linlin normal at right with dissolve
    show hanze normal at left with dissolve
    show chenghui normal at center with dissolve

    "三个人走出艺术楼。天边的云被染成橘红色和紫色，一层一层的，像没干透的水彩。"

    scene bg_sunset_sky with dissolve

    "风从远处吹来，带着一天结束时的温和与凉意。"

    "三个人的影子被拉得很长，交叠在落日的余晖里。"

    "而故事，才刚刚开始。"

    scene black with dissolve

    "—— 第4话 完 ——"

# ============================================================
# 第5话：耳机、糖，还有一点期待
# ============================================================

label chapter5:
    scene black
    play music "audio/fuyouderichang.mp3" fadein 2.0

    "乐队第一次的排练完美结束，涵泽发现自己多了个小习惯。"

    "有时候在午休的时候，他会不自觉地往艺术楼的方向走。每次走到楼下才想起来，今天没有排练。然后在走廊中间愣两秒，又转身回去。"

    "很蠢，但也说不上来什么原因。"

    scene bg_school_art_building with dissolve

    "周三中午，涵泽这次没有回去。"

    "今天排练厅的门开着一条缝，里面有人在轻轻哼歌。"

    "涵泽推开门，走了进去。"

    scene bg_rehearsal_room with dissolve
    play music "audio/yanzhiqingyu.mp3" fadein 2.0

    show linlin normal at center with dissolve

    "林霖坐在窗台上看着远方，吉他背在身后，嘴里哼着排练时的旋律，阳光落在他半边脸上，发丝被照得发亮。"

    "看到涵泽，林霖停了下来，有些惊讶地问道。"

    linlin "欸，涵泽！你怎么来了？"

    show hanze normal at right with dissolve

    hanze "……路过。"

    linlin "午休路过艺术楼？"

    "林霖的耳朵疑惑地歪了一下。"

    linlin "你从食堂到教室，怎么也绕不到这边吧？"

    "涵泽没说话。"

    "林霖也没追问。他从窗台上跳下来，把吉他放到椅子上，走到墙边柜子拉开一个抽屉——水、充电线、乐器备用弦、面包……"

    "林霖从里面拿出一包东西，递过来。是一包饼干。"

    linlin "我还没吃呢，要不你饭后加个餐？陪我吃一点。"

    hanze "你怎么在这里放吃的？"

    linlin "排练的时候会饿啊，而且有时候想弹吉他了，我在中午一下课直接就会过来的。"

    hanze "你准备的可真充分。"

    "涵泽一边说，一边拆开饼干，在林霖旁边的椅子上坐下。"

    linlin "涵泽。"

    hanze "嗯。"

    linlin "你周末有事吗？"

    hanze "没有。怎么了？"

    linlin "想去看个东西。"

    "林霖的语气有些认真。"

    linlin "之前路过一家琴行，看到一把二手的木吉他，颜色特别好看。想让你帮我看看值不值得买。"

    hanze "我又不懂吉他。"

    linlin "你懂音色啊。"

    "林霖看着涵泽，那双异色的眼睛里有一些很认真的东西。"

    linlin "你听东西比我细，你说好，那就不会差。"

    "涵泽把剩下半块饼干塞进嘴里，嚼了两口，略带含糊地问。"

    hanze "几点？"

    linlin "那就下午两点？看完可以去排练。程辉说那周有事，不来，就我们两个。"

    hanze "行。"

    linlin "那好，就这样定好了！诶，对了对了，我这几天新写了一个小样，你听听看！"

    play music "audio/yongyuandeshunjian.mp3" fadein 2.0

    "林霖有些兴奋，拿起耳机，身子靠近，手指拨开涵泽的垂耳，轻轻把耳机塞了进去。"

    "涵泽身体僵了一下，感觉到了林霖的指尖蹭过他的耳廓。"

    "旋律从耳边流进来。风格和那天排练的时候不太一样。"

    "听完一曲，涵泽伸手摸了一下自己的耳朵——刚才被碰过的地方，好像现在还留着一点温度。"

    hanze "嗯……转调的地方，提前两小节进会更好听。"

    "涵泽的声音比平时小了一点。"

    "林霖想了想，把手机拿回来，在那一段备注了一下。"

    linlin "好，那我回去改。"

    "他抬头看了涵泽一眼。"

    linlin "嗯？涵泽你耳朵怎么红了？"

    hanze "……耳机太紧了。"

    play music "audio/hefengchuifu.mp3" fadein 2.0

    "又安静了一会儿。"

    "维沐从门口探进半个脑袋的时候，涵泽正侧过头去看林霖手机屏幕上的谱子，两个人头挨着头，距离很近。"

    "维沐站在门口，看了两秒。"

    show weimu normal at left with dissolve

    weimu "……窝诗不诗打扰到泥俩了？"

    "涵泽的耳朵动了一下，直起身子说道。林霖则完全不在意，笑着朝维沐招手。"

    hanze "没有，只是在看编曲。"

    linlin "进来啊，你怎么也来了？"

    "维沐走进来，在离他们两步远的椅子上坐下，从背包里掏出画本打开，上面是学校一些地区淡淡的轮廓。"

    weimu "新环境很适合画画。"

    "维沐翻着画本。"

    weimu "Je voulais noter quelques croquis……今天刚好走到介里。"

    "他的目光在涵泽和林霖之间转了一圈，薄荷绿的眼睛里有些别样的光，像看到什么有趣的东西，但没有说出来。"

    "涵泽看了他一眼。维沐也与他对视了一眼，微微笑了一下。"

    h_thought "怎么感觉这意思是「我知道，我不说」？"

    "涵泽把目光移开，站起身说道。"

    hanze "那就这样吧，我先回教室看书去了……"

    hide hanze with dissolve

    scene black with dissolve
    play music "audio/anxiang.mp3" fadein 2.0

    "周五晚上，涵泽躺在床上，盯着天花板。"

    "手机亮着，林霖发来消息。"

    "「明天下午两点，老地方见！」"

    "涵泽打了两个字：「知道」。"

    "发完之后，涵泽把手机扣在胸口，闭上眼睛。"

    "自己的心跳比平时快了一些——只是因为明天要出门，和琴行无关，和林霖无关。"

    "涵泽在心里这样告诉自己。"

    h_thought "……不过，骗谁呢。"

    scene bg_street_evening with dissolve
    play music "audio/lingzhige.mp3" fadein 2.0

    "周六下午两点，涵泽准时到了琴行。"

    "林霖已经在里面了，站在一面挂满吉他的墙前面，仰着头看着。"

    show linlin normal at center with dissolve

    hanze "哪一把？"

    show hanze normal at right with dissolve

    linlin "来啦！就是那把。"

    "林霖指了指挂在最上面的那把——原木色，琴身上自然的木纹不那么亮，有一种用了很久才会有的温润。"

    "老板把琴取下来递给林霖。林霖抱在怀里，拨了一下空弦，弹了一小段，然后抬头看涵泽。"

    linlin "怎么样？"

    hanze "比你那把声音沉一点。"

    linlin "嗯。"

    hanze "但更暖，温和一些。"

    "林霖的眼睛亮了一下。"

    linlin "对，就是那种感觉。"

    "他又弹了一遍刚才那段，这次弹得更慢，让音符在空气里多待了一会儿。"

    "涵泽听着，忽然说。"

    hanze "买了吧。"

    linlin "啊？"

    hanze "你不是喜欢吗？"

    "林霖低头看了看那把吉他，又抬头看了看涵泽，笑了一下。"

    linlin "你说的对。喜欢就够了。"

    "他把琴递给老板。"

    linlin "我买了。"

    "走出来的时候，涵泽口袋里多了一颗林霖塞给他的糖。"

    linlin "涵泽平时吃糖吗？"

    hanze "不怎么吃。"

    linlin "那今天和我吃一颗。"

    "林霖从口袋里掏出一颗，剥开糖纸，自己塞进嘴里，含混地说。"

    linlin "甜的会让心情变好。"

    "涵泽没说话，也把糖含在嘴里。"

    "甜得有点过分，但他没有吐掉。"

    play music "audio/chenxi.mp3" fadein 2.0

    linlin "涵泽。"

    hanze "嗯。"

    linlin "你最近是不是排练来得越来越早了？"

    "涵泽的脚步顿了一下。"

    hanze "……有吗？"

    linlin "有啊。"

    "林霖偏头看他，嘴角还挂着一点笑。"

    linlin "以前你都是精准踩着点来，现在每次都比我还早，嗯……上次我还看到你在排练厅里坐着发呆来着。"

    hanze "那是……"

    linlin "是什么？"

    "涵泽想编一个理由。但发现自己那些平时运转流畅的逻辑链，到了林霖面前就会有时卡住。"

    hanze "没什么。"

    "林霖没有追问。他背着吉他走在前面，步子很轻，尾巴在身后晃着。"

    "涵泽看着他的背影，意识到一件事。"

    "他现在在期待。"

    "期待着明天见。期待林霖分他一半耳机，期待那些没头没尾的、不需要理由的、和他待在一起的时间。"

    h_thought "期待……"

    scene black with dissolve
    play music "audio/xingzoudeqianbao.mp3" fadein 2.0

    "周日晚上，群里又热闹起来。"

    "林霖发了一段自己用新吉他弹的小样。"

    # ── 准备聊天数据 ──
    $ phone_chat_msgs = [
        ("林霖", "新琴的第一首录音！\n给落日地平线！", "linlin_head"),
        ("程辉", "好听。", "chenghui_head"),
        ("维沐", "😊", "weimu_head"),
        ("星伫", "+1", "xingzhu_head"),
    ]

    # ── 弹出手机聊天界面 ──
    call screen phone_chat

    "涵泽把那段录音听了好几遍。他本来想说点什么，但打了几个字又删掉了。"

    "最后他只发了一个字。"

    $ phone_chat_msgs = [
        ("涵泽", "嗯", "hanze_head"),
        ("林霖", "好敷衍哦，你们多说点嘛，\n有什么感受、意见什么的！", "linlin_head"),
        ("林霖", "要不，下周我们出去外面排练吧！\n换个地方也许有更好效果，\n也可以当我们乐队和「老粉」出去团建！", "linlin_head"),
        ("林霖", "有没有什么地方推荐的\n@全体成员", "linlin_head"),
    ]

    call screen phone_chat

    scene bg_school_hallway with dissolve
    play music "audio/yanzhiqingyu.mp3" fadein 2.0

    "涵泽看着手机，手上回应着分析了几个地点，但心思却不在上面。"

    "他想起前两天在走廊上碰到了维沐。"

    "维沐抱着画本，刚从画室出来，看到涵泽，停了一下脚步。他张了张嘴，犹豫了一会儿要不要说话。"

    "开口道。"

    show weimu normal at center with dissolve

    weimu "涵泽。"

    show hanze normal at right with dissolve

    hanze "嗯？"

    weimu "泥最近……"

    "维沐的语速很慢，每个字之间都有些很短的停顿，像在从一条不常走的路上找方向。"

    weimu "Un peu différent……和以前有点布一样。"

    hanze "哪里不一样？"

    "维沐想了想，没有回答。"

    "他走上前拍了拍涵泽的肩膀，只是笑了一下——眼睛里表达着「我懂」的意思。"

    hide weimu with dissolve

    "涵泽站在原地，看着维沐的背影消失在走廊拐角。"

    h_thought "我最近怎么老是在思考时走偏……"

    "回过神来，涵泽看着群里不断蹦出的消息，只感觉自己心不太平静。"

    h_thought "——对林霖？对团建？期待？期待？……"

    scene black with dissolve
    play music "audio/chenxi.mp3" fadein 2.0

    "耳边又回响起那天耳机里的旋律。"

    "还有林霖靠近时的温度。"

    "还有那颗糖在舌尖慢慢化开的味道。"

    "很甜。"

    "他没有吐掉。"

    "—— 第5话 完 ——"

# ============================================================
# 章节选择（调试用）
# ============================================================

label chapter_select:
    menu:
        "第1话":
            jump start
        "第2话":
            jump chapter2
        "第3话":
            jump chapter3
        "第4话":
            jump chapter4
        "第5话":
            jump chapter5
