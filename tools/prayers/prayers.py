"""Prayer guide content for prayerfulrosary.ca/prayers/. Edited by hand; build.py renders it.

Texts quoted here are traditional, public-domain English forms. Do not add texts owned by an
order or publisher (for example the Litany of Trust, Sisters of Life) without permission.
Each guide: how to pray it, then the Prayerful Rosary video of it."""

OUR_FATHER = ("Our Father, who art in heaven, hallowed be thy name; thy kingdom come; thy will be done "
              "on earth as it is in heaven. Give us this day our daily bread; and forgive us our trespasses "
              "as we forgive those who trespass against us; and lead us not into temptation, but deliver us from evil. Amen.")
HAIL_MARY = ("Hail Mary, full of grace, the Lord is with thee; blessed art thou among women, and blessed is the fruit "
             "of thy womb, Jesus. Holy Mary, Mother of God, pray for us sinners, now and at the hour of our death. Amen.")
GLORY_BE = ("Glory be to the Father, and to the Son, and to the Holy Spirit. As it was in the beginning, "
            "is now, and ever shall be, world without end. Amen.")
CREED = ("I believe in God, the Father almighty, Creator of heaven and earth; and in Jesus Christ, his only Son, our Lord; "
         "who was conceived by the Holy Spirit, born of the Virgin Mary, suffered under Pontius Pilate, was crucified, died, "
         "and was buried. He descended into hell; the third day he rose again from the dead; he ascended into heaven, and is "
         "seated at the right hand of God the Father almighty; from thence he shall come to judge the living and the dead. "
         "I believe in the Holy Spirit, the holy Catholic Church, the communion of saints, the forgiveness of sins, "
         "the resurrection of the body, and life everlasting. Amen.")
FATIMA = ("O my Jesus, forgive us our sins, save us from the fires of hell, and lead all souls to heaven, "
          "especially those in most need of thy mercy.")
HAIL_HOLY_QUEEN = ("Hail, holy Queen, Mother of mercy, our life, our sweetness and our hope. To thee do we cry, poor banished "
                   "children of Eve; to thee do we send up our sighs, mourning and weeping in this valley of tears. Turn then, "
                   "most gracious advocate, thine eyes of mercy toward us; and after this our exile, show unto us the blessed "
                   "fruit of thy womb, Jesus. O clement, O loving, O sweet Virgin Mary. Pray for us, O holy Mother of God, "
                   "that we may be made worthy of the promises of Christ.")
SIGN = "In the name of the Father, and of the Son, and of the Holy Spirit. Amen."
LAMB = ("Lamb of God, who takes away the sins of the world, spare us, O Lord. Lamb of God, who takes away the sins of the world, "
        "graciously hear us, O Lord. Lamb of God, who takes away the sins of the world, have mercy on us.")

# step = (heading, explanation, prayer text or None)
PRAYERS = [
 dict(slug="how-to-pray-the-rosary", kind="Rosary", name="The Holy Rosary",
      h1="How to Pray the Rosary",
      title="How to Pray the Rosary: Step by Step, with Video",
      desc="How to pray the Holy Rosary step by step: the prayers, the five decades, which mysteries to pray each day, and a video to pray along with.",
      video="jNryPJRGhq8", minutes="20 to 25 minutes",
      intro=("The Rosary is a prayer of the Gospel. On each decade we pray one Our Father and ten Hail Marys while we think "
             "about one mystery of the life of Jesus and Mary. Five decades make one Rosary."),
      need="A rosary, or your fingers to count the ten Hail Marys.",
      steps=[
        ("Make the Sign of the Cross", "Holding the crucifix.", SIGN),
        ("Pray the Apostles' Creed", "Still on the crucifix.", CREED),
        ("Pray the Our Father", "On the first large bead.", OUR_FATHER),
        ("Pray three Hail Marys", "On the next three small beads, for an increase of faith, hope and charity.", HAIL_MARY),
        ("Pray the Glory Be", "", GLORY_BE),
        ("Announce the first mystery, then pray the Our Father", "On the large bead. Name the mystery of the day (see the list below).", None),
        ("Pray ten Hail Marys", "On the ten small beads, thinking about the mystery.", None),
        ("Pray the Glory Be and the Fatima Prayer", "The Fatima Prayer is a custom many families add after each decade.", FATIMA),
        ("Pray the other four decades", "Announce each mystery, then Our Father, ten Hail Marys, Glory Be and Fatima Prayer.", None),
        ("Pray the Hail, Holy Queen", "After the fifth decade.", HAIL_HOLY_QUEEN),
        ("Close with the Sign of the Cross", "", SIGN),
      ],
      extra=[("Which mysteries to pray each day",
              "Monday and Saturday: Joyful. Tuesday and Friday: Sorrowful. Wednesday and Sunday: Glorious. Thursday: Luminous. "
              "This is the weekly order Saint John Paul II proposed in Rosarium Virginis Mariae (2002)."),
             ("The Joyful Mysteries", "The Annunciation · The Visitation · The Nativity · The Presentation in the Temple · The Finding of Jesus in the Temple"),
             ("The Sorrowful Mysteries", "The Agony in the Garden · The Scourging at the Pillar · The Crowning with Thorns · The Carrying of the Cross · The Crucifixion"),
             ("The Glorious Mysteries", "The Resurrection · The Ascension · The Descent of the Holy Spirit · The Assumption of Mary · The Coronation of Mary"),
             ("The Luminous Mysteries", "The Baptism of Jesus · The Wedding at Cana · The Proclamation of the Kingdom · The Transfiguration · The Institution of the Eucharist")],
      related=["divine-mercy-chaplet", "seven-sorrows-chaplet", "litany-of-loreto"]),

 dict(slug="divine-mercy-chaplet", kind="Chaplet", name="Divine Mercy Chaplet",
      h1="How to Pray the Divine Mercy Chaplet",
      title="How to Pray the Divine Mercy Chaplet, with Video",
      desc="How to pray the Divine Mercy Chaplet on rosary beads, step by step, with the words for each bead and a video to pray along with.",
      video="IeQpRKnGEtQ", minutes="about 10 minutes",
      intro=("Jesus taught this chaplet to Saint Faustina Kowalska in 1935. It is prayed on ordinary rosary beads, and many "
             "people pray it at three o'clock in the afternoon, the Hour of Mercy, when Jesus died on the cross."),
      need="A rosary.",
      steps=[
        ("Make the Sign of the Cross", "", SIGN),
        ("Pray one Our Father, one Hail Mary and the Apostles' Creed", "On the beads before the first decade.", None),
        ("On each large bead, pray:", "This begins every decade.",
         "Eternal Father, I offer you the Body and Blood, Soul and Divinity of your dearly beloved Son, our Lord Jesus Christ, "
         "in atonement for our sins and those of the whole world."),
        ("On each of the ten small beads, pray:", "",
         "For the sake of his sorrowful Passion, have mercy on us and on the whole world."),
        ("Repeat for all five decades", "", None),
        ("To close, pray three times:", "",
         "Holy God, Holy Mighty One, Holy Immortal One, have mercy on us and on the whole world."),
        ("End with the Sign of the Cross", "Some add \"Jesus, I trust in you.\"", None),
      ],
      extra=[("When to pray it", "Any time, especially at 3 PM. As a novena it is prayed for nine days from Good Friday to Divine Mercy Sunday, the Sunday after Easter.")],
      related=["how-to-pray-the-rosary", "st-michael-chaplet", "chaplet-of-the-precious-blood"]),

 dict(slug="st-michael-chaplet", kind="Chaplet", name="St. Michael Chaplet",
      h1="How to Pray the Chaplet of St. Michael",
      title="How to Pray the Chaplet of St. Michael the Archangel, with Video",
      desc="How to pray the Chaplet of St. Michael the Archangel: the nine salutations to the choirs of angels, step by step, with a video to pray along with.",
      video="Q7-oxMQU3lw", minutes="about 15 minutes",
      intro=("The Chaplet of St. Michael honours the nine choirs of angels. Tradition says Saint Michael asked a Portuguese "
             "Carmelite, Antonia d'Astonac, to spread it in the 1700s, and Pope Pius IX approved it in 1851."),
      need="A St. Michael chaplet (nine groups of three beads), or count on a rosary or your fingers.",
      steps=[
        ("Begin with this opening, then the Glory Be", "",
         "O God, come to my assistance. O Lord, make haste to help me."),
        ("Pray the nine salutations", "For each choir: say the salutation, then one Our Father and three Hail Marys.", None),
        ("1. Seraphim", "",
         "By the intercession of Saint Michael and the celestial choir of Seraphim, may the Lord make us worthy to burn with the fire of perfect charity. Amen."),
        ("2 to 9. The other choirs", "Cherubim, Thrones, Dominions, Virtues, Powers, Principalities, Archangels and Angels, each asking a grace: the video prays every salutation in full.", None),
        ("Pray four Our Fathers", "One each in honour of Saint Michael, Saint Gabriel, Saint Raphael and your Guardian Angel.", None),
        ("Close with the antiphon to Saint Michael and the final prayer", "Prayed in full in the video.", None),
      ],
      extra=[("When to pray it", "Any day, and especially in times of spiritual struggle and on the Feast of the Archangels, September 29.")],
      related=["divine-mercy-chaplet", "litany-of-the-saints", "how-to-pray-the-rosary"]),

 dict(slug="seven-sorrows-chaplet", kind="Chaplet", name="Seven Sorrows Chaplet",
      h1="How to Pray the Seven Sorrows Chaplet",
      title="How to Pray the Seven Sorrows Chaplet of Mary, with Video",
      desc="How to pray the Chaplet of the Seven Sorrows of Mary: the seven sorrows, seven Hail Marys each, and a video to pray along with.",
      video="ZLoof1xL2jI", minutes="about 25 minutes",
      intro=("In this chaplet we walk with Our Lady through seven sorrows of her life. The devotion was spread by the Servite "
             "Order, and the Church keeps the memorial of Our Lady of Sorrows on September 15."),
      need="A Seven Sorrows chaplet (seven groups of seven beads), or count on your fingers.",
      steps=[
        ("Make the Sign of the Cross and an act of contrition", "Tell God you are sorry for your sins.", None),
        ("For each sorrow: announce it, pray one Our Father and seven Hail Marys", "Think about Mary's heart in that moment.", None),
        ("The seven sorrows", "1. The prophecy of Simeon · 2. The flight into Egypt · 3. The loss of the Child Jesus in the Temple · "
         "4. Mary meets Jesus on the way to Calvary · 5. Jesus dies on the cross · 6. Jesus is taken down from the cross · 7. Jesus is laid in the tomb", None),
        ("Pray three more Hail Marys", "In honour of the tears Our Lady shed.", None),
        ("Close with the Sign of the Cross", "", None),
      ],
      extra=[("When to pray it", "Fridays, during Lent, and on September 15.")],
      related=["how-to-pray-the-rosary", "litany-of-loreto", "chaplet-of-the-precious-blood"]),

 dict(slug="chaplet-of-the-precious-blood", kind="Chaplet", name="Chaplet of the Precious Blood",
      h1="How to Pray the Chaplet of the Precious Blood",
      title="How to Pray the Chaplet of the Precious Blood, with Video",
      desc="How to pray the Chaplet of the Precious Blood: seven mysteries of Jesus shedding his blood, 33 Our Fathers, and a video to pray along with.",
      video="cyrZsv8lLYM", minutes="about 20 minutes",
      intro=("This chaplet remembers seven times Jesus shed his blood for us. It has 33 Our Fathers, one for each year of his "
             "life on earth. Saint Gaspar del Bufalo spread it in the 1800s, and July is the month of the Precious Blood."),
      need="Nothing but time; a chaplet or your fingers help you count.",
      steps=[
        ("Make the Sign of the Cross", "", SIGN),
        ("For each of the first six mysteries: announce it, pray five Our Fathers and one Glory Be", "", None),
        ("For the seventh mystery: pray three Our Fathers and one Glory Be", "5 × 6 + 3 = 33 Our Fathers.", None),
        ("The seven mysteries", "1. The Circumcision · 2. The Agony in the Garden · 3. The Scourging at the Pillar · 4. The Crowning with Thorns · "
         "5. The Carrying of the Cross · 6. The Crucifixion · 7. The piercing of his side", None),
        ("Close with the Sign of the Cross", "", None),
      ],
      extra=[("When to pray it", "Any day, especially Fridays and through the month of July.")],
      related=["divine-mercy-chaplet", "seven-sorrows-chaplet", "litany-of-the-sacred-heart"]),

 dict(slug="litany-of-the-saints", kind="Litany", name="Litany of the Saints",
      h1="How to Pray the Litany of the Saints",
      title="How to Pray the Litany of the Saints, with Video",
      desc="How to pray the Litany of the Saints, the Church's oldest litany: its parts, the responses, and a video to pray along with.",
      video="UtpPKtMmj6E", minutes="about 10 minutes",
      intro=("The Litany of the Saints is one of the oldest prayers of the Church. We ask Mary, the angels and the saints to pray "
             "for us, then ask Christ to deliver us. The Church sings it at the Easter Vigil, at baptisms and at ordinations."),
      need="Nothing. Pray it alone, or with one person leading and everyone answering.",
      steps=[
        ("Begin", "The leader says each line; all answer.", "Lord, have mercy. Christ, have mercy. Lord, have mercy."),
        ("Call on the saints, answering \"pray for us\"", "Holy Mary, Mother of God, pray for us. Saint Michael, pray for us. "
         "Saint Joseph, pray for us. Saint Peter and Saint Paul, pray for us... and on through the apostles, martyrs, and holy men and women.", None),
        ("Ask Christ for help, answering \"Lord, deliver us\" and \"Lord, hear our prayer\"", "From all evil, Lord, deliver us. From every sin, Lord, deliver us...", None),
        ("End with the Lamb of God", "", LAMB),
      ],
      extra=[("A good habit", "Add your own patron saints and the saints of your family to the list."),
             ("When to pray it", "All Saints' Day (November 1), the Easter Vigil, and before big moments in life.")],
      related=["litany-of-loreto", "litany-of-st-joseph", "st-michael-chaplet"]),

 dict(slug="litany-of-loreto", kind="Litany", name="Litany of Loreto",
      h1="How to Pray the Litany of Loreto",
      title="How to Pray the Litany of Loreto, with Video",
      desc="How to pray the Litany of Loreto, the Litany of the Blessed Virgin Mary: the titles of Our Lady, the response, and a video to pray along with.",
      video="EiDdbElQNm4", minutes="about 5 minutes",
      intro=("The Litany of Loreto calls on Mary by her many titles, from \"Mother of Christ\" to \"Queen of Peace\". It is named "
             "after the shrine of Loreto in Italy, and Pope Sixtus V approved it in 1587. In 2020 Pope Francis added "
             "\"Mother of Mercy\", \"Mother of Hope\" and \"Solace of Migrants\"."),
      need="Nothing. It is often prayed after the Rosary.",
      steps=[
        ("Begin with \"Lord, have mercy\" and the invocations of the Holy Trinity", "", "Lord, have mercy. Christ, have mercy. Lord, have mercy."),
        ("Pray Mary's titles, answering \"pray for us\" to each", "Holy Mary, pray for us. Holy Mother of God, pray for us. Mother of Christ, pray for us...", None),
        ("End with the Lamb of God", "", LAMB),
        ("Pray the versicle and the closing prayer", "", "Pray for us, O holy Mother of God, that we may be made worthy of the promises of Christ."),
      ],
      extra=[("When to pray it", "After the Rosary, on Saturdays, in May and October, and on Marian feasts.")],
      related=["how-to-pray-the-rosary", "litany-of-our-lady-of-perpetual-help", "seven-sorrows-chaplet"]),

 dict(slug="litany-of-st-joseph", kind="Litany", name="Litany of St. Joseph",
      h1="How to Pray the Litany of St. Joseph",
      title="How to Pray the Litany of St. Joseph, with Video",
      desc="How to pray the Litany of St. Joseph, guardian of the Holy Family and patron of the Church, with the response and a video to pray along with.",
      video="SI0R2C5jFno", minutes="about 7 minutes",
      intro=("Pope Pius X approved the Litany of St. Joseph for the whole Church in 1909. In 2021 Pope Francis added seven new "
             "titles, among them \"Guardian of the Redeemer\", \"Patron of exiles\" and \"Patron of the poor\"."),
      need="Nothing.",
      steps=[
        ("Begin with \"Lord, have mercy\" and the invocations of the Holy Trinity", "", None),
        ("Pray Joseph's titles, answering \"pray for us\"", "Saint Joseph, pray for us. Renowned offspring of David, pray for us. Spouse of the Mother of God, pray for us...", None),
        ("End with the Lamb of God and the closing prayer", "", LAMB),
      ],
      extra=[("When to pray it", "Wednesdays, the month of March, and his feasts on March 19 and May 1.")],
      related=["litany-of-the-saints", "how-to-pray-the-rosary", "infant-of-prague-novena"]),

 dict(slug="litany-of-the-sacred-heart", kind="Litany", name="Litany of the Sacred Heart",
      h1="How to Pray the Litany of the Sacred Heart of Jesus",
      title="How to Pray the Litany of the Sacred Heart of Jesus, with Video",
      desc="How to pray the Litany of the Sacred Heart of Jesus: its 33 invocations, the response, and a video to pray along with.",
      video="xz0xyuwv2tE", minutes="about 5 minutes",
      intro=("This litany has 33 invocations of the Heart of Jesus, one for each year of his life. Pope Leo XIII approved it "
             "for public prayer in 1899."),
      need="Nothing.",
      steps=[
        ("Begin with \"Lord, have mercy\" and the invocations of the Holy Trinity", "", None),
        ("Pray the invocations, answering \"have mercy on us\"", "Heart of Jesus, Son of the Eternal Father, have mercy on us. Heart of Jesus, full of goodness and love, have mercy on us...", None),
        ("End with the Lamb of God and the closing prayer", "", LAMB),
      ],
      extra=[("When to pray it", "First Fridays, the month of June, and the Solemnity of the Sacred Heart.")],
      related=["litany-of-the-holy-name", "divine-mercy-chaplet", "surrender-novena"]),

 dict(slug="litany-of-the-holy-name", kind="Litany", name="Litany of the Holy Name of Jesus",
      h1="How to Pray the Litany of the Holy Name of Jesus",
      title="How to Pray the Litany of the Holy Name of Jesus, with Video",
      desc="How to pray the Litany of the Most Holy Name of Jesus: the invocations, the responses, and a video to pray along with.",
      video="5Gw9vA4tZMg", minutes="about 6 minutes",
      intro=("This litany honours the name of Jesus, the name above every other name (Philippians 2:9). The Church keeps the "
             "memorial of the Most Holy Name of Jesus on January 3."),
      need="Nothing.",
      steps=[
        ("Begin with \"Lord, have mercy\" and the invocations of the Holy Trinity", "", None),
        ("Pray the invocations, answering \"have mercy on us\"", "Jesus, Son of the living God, have mercy on us. Jesus, splendour of the Father, have mercy on us...", None),
        ("Pray the petitions, answering \"Jesus, deliver us\"", "From all evil, Jesus, deliver us. From all sin, Jesus, deliver us...", None),
        ("End with the Lamb of God and the closing prayer", "", LAMB),
      ],
      extra=[("When to pray it", "January, the month of the Holy Name, and January 3.")],
      related=["litany-of-the-sacred-heart", "litany-of-the-saints", "divine-mercy-chaplet"]),

 dict(slug="litany-of-our-lady-of-perpetual-help", kind="Litany", name="Litany of Our Lady of Perpetual Help",
      h1="How to Pray the Litany of Our Lady of Perpetual Help",
      title="How to Pray the Litany of Our Lady of Perpetual Help, with Video",
      desc="How to pray the Litany of Our Lady of Perpetual Help, with the story of the icon, the response, and a video to pray along with.",
      video="UhSsz2ojESI", minutes="about 7 minutes",
      intro=("The icon of Our Mother of Perpetual Help shows the Child Jesus running to his Mother as angels show him the "
             "instruments of his Passion. It has been honoured in Rome since 1499, and in 1866 Pope Pius IX gave it to the "
             "Redemptorists to make known. This litany is a private devotion: you can pray it alone or with your family."),
      need="Nothing.",
      steps=[
        ("Begin with \"Lord, have mercy\"", "", None),
        ("Pray Mary's titles, answering \"pray for us\"", "Our Mother of Perpetual Help, pray for us...", None),
        ("End with the Lamb of God and the closing prayer", "", LAMB),
      ],
      extra=[("When to pray it", "Wednesdays (the day of the Perpetual Help novena in many parishes) and her feast on June 27.")],
      related=["litany-of-loreto", "how-to-pray-the-rosary", "seven-sorrows-chaplet"]),

 dict(slug="surrender-novena", kind="Novena", name="Surrender Novena",
      h1="How to Pray the Surrender Novena",
      title="How to Pray the Surrender Novena of Fr. Dolindo, with Video",
      desc="How to pray the Surrender Novena of Fr. Dolindo Ruotolo for nine days, with the refrain and a video to pray along with.",
      video="Qnun4O_oogA", minutes="about 5 minutes a day",
      intro=("Father Dolindo Ruotolo (1882 to 1970), a priest of Naples, wrote this novena of trust. Each day you read a short "
             "reflection in which Jesus speaks to the soul, then repeat one line of surrender."),
      need="Nine days and a quiet moment each day.",
      steps=[
        ("Read the day's reflection", "There is one for each of the nine days; the video prays them.", None),
        ("Then pray ten times:", "", "O Jesus, I surrender myself to you, take care of everything!"),
        ("Repeat for nine days in a row", "If you miss a day, start again, or simply continue: God sees the trust.", None),
      ],
      extra=[("When to pray it", "Any time you are worried or facing a decision.")],
      related=["divine-mercy-chaplet", "litany-of-the-sacred-heart", "how-to-pray-the-rosary"]),

 dict(slug="st-andrew-christmas-novena", kind="Novena", name="St. Andrew Christmas Novena",
      h1="How to Pray the St. Andrew Christmas Novena",
      title="How to Pray the St. Andrew Christmas Novena (15 Times a Day)",
      desc="How to pray the St. Andrew Christmas Novena 15 times a day from November 30 to Christmas, with the full prayer and a video to pray along with.",
      video="uAkhhsNtPZg", minutes="about 1 minute each time",
      intro=("This Advent prayer begins on the Feast of Saint Andrew, November 30, and is prayed 15 times every day until Christmas. "
             "It is called a novena though it lasts the whole of Advent."),
      need="Something to count fifteen, such as a rosary.",
      steps=[
        ("Pray this prayer 15 times a day", "All at once, or spread through the day.",
         "Hail and blessed be the hour and moment in which the Son of God was born of the most pure Virgin Mary, at midnight, "
         "in Bethlehem, in piercing cold. In that hour vouchsafe, O my God, to hear my prayer and grant my desires, through the "
         "merits of our Saviour Jesus Christ, and of his blessed Mother. Amen."),
        ("Name your intention", "Bring one intention to God for the whole of Advent.", None),
        ("Continue every day until Christmas Day", "", None),
      ],
      extra=[("Started late?", "Begin today. Some people make up the missed prayers; others simply start where they are.")],
      related=["infant-of-prague-novena", "how-to-pray-the-rosary", "surrender-novena"]),

 dict(slug="infant-of-prague-novena", kind="Novena", name="Infant of Prague Novena",
      h1="How to Pray the Infant of Prague Novena",
      title="How to Pray the Infant of Prague Novena, with Video",
      desc="How to pray the novena to the Infant Jesus of Prague, with its story, how to pray it for nine days or nine hours, and a video to pray along with.",
      video="BuSWM1fYMe8", minutes="about 6 minutes",
      intro=("The statue of the Infant Jesus of Prague has been honoured by the Carmelites in Prague since 1628. Father Cyril "
             "of the Mother of God restored it and spread the devotion, and his prayer is still prayed today."),
      need="Nothing.",
      steps=[
        ("Pray the novena prayer", "Pray along with the video, which has the novena prayer and the prayer of Father Cyril.", None),
        ("Choose how to pray it", "As a novena of nine days, or as the nine-hour novena: the same prayer every hour for nine hours in a row.", None),
        ("Before Christmas", "Many families pray it as a Christmas novena from December 16 to 24.", None),
      ],
      extra=[("When to pray it", "Before Christmas, on the 25th of each month, and in any urgent need.")],
      related=["st-andrew-christmas-novena", "litany-of-st-joseph", "how-to-pray-the-rosary"]),
]
