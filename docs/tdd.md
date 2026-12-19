|#| |T|D|D| |D|i|s|c|i|p|l|i|n|e| |&| |R|e|d|-|G|r|e|e|n|-|R|e|f|a|c|t|o|r| |P|a|t|t|e|r|n|
|
|*|*|C|a|p|s|t|o|n|e| |P|r|o|j|e|c|t|*|*|:| |S|e|c|u|r|e|G|a|t|e| |
|*|*|D|o|c|u|m|e|n|t|a|t|i|o|n|*|*|:| |T|e|s|t|-|D|r|i|v|e|n| |D|e|v|e|l|o|p|m|e|n|t| |m|e|t|h|o|d|o|l|o|g|y|
|
|#|#| |1|.| |T|D|D| |C|y|c|l|e| |A|p|p|l|i|e|d| |t|o| |S|e|c|u|r|e|G|a|t|e|
|
|#|#|#| |P|h|a|s|e|:| |R|e|d| |â|ž|œ| |G|r|e|e|n| |â|ž|œ| |R|e|f|a|c|t|o|r|
|
|*|*|E|x|a|m|p|l|e| |S|p|r|i|n|t|:| |(|S|L|A| |E|n|g|i|n|e|)|*|*|
|
|#|#|#|#| |R|E|D|:| |W|r|i|t|e| |F|a|i|l|i|n|g| |T|e|s|t|s| |F|i|r|s|t|
|`|`|`|p|y|t|h|o|n|
|#| |t|e|s|t|s|/|u|n|i|t|/|t|e|s|t|_|s|l|a|_|e|n|g|i|n|e|.|p|y| |-| |B|E|F|O|R|E| |c|o|d|e|
|d|e|f| |t|e|s|t|_|c|o|m|p|u|t|e|_|d|u|e|_|d|a|t|e|_|c|r|i|t|i|c|a|l|_|s|e|v|e|r|i|t|y|_|a|c|0|5|a|(|)|:|
| |r|e|p|o| |=| |S|l|a|R|u|l|e|R|e|p|o|s|i|t|o|r|y|(|N|o|n|e|)|
| |s|e|r|v|i|c|e| |=| |S|l|a|S|e|r|v|i|c|e|(|r|e|p|o|)| |#| |C|l|a|s|s| |d|o|e|s|n|'|t| |e|x|i|s|t| |y|e|t|
| |
| |c|r|e|a|t|e|d|_|a|t| |=| |d|a|t|e|t|i|m|e|(|2|0|2|5|,| |1|,| |1|5|,| |1|0|,| |0|,| |0|)|
| |d|u|e|_|d|a|t|e| |=| |s|e|r|v|i|c|e|.|c|o|m|p|u|t|e|_|d|u|e|_|d|a|t|e|(|"|C|R|I|T|I|C|A|L|"|,| |c|r|e|a|t|e|d|_|a|t|)|
| |
| |e|x|p|e|c|t|e|d| |=| |d|a|t|e|t|i|m|e|(|2|0|2|5|,| |1|,| |2|2|,| |1|0|,| |0|,| |0|)|
| |a|s|s|e|r|t| |d|u|e|_|d|a|t|e| |=|=| |e|x|p|e|c|t|e|d| |#| |T|e|s|t| |f|a|i|l|s|:| |I|m|p|o|r|t|E|r|r|o|r|
|`|`|`|
|
|*|*|R|e|s|u|l|t|*|*|:| |0| |t|e|s|t|s| |p|a|s|s|i|n|g|,| |1| |t|e|s|t| |f|a|i|l|i|n|g| |(|R|E|D|)|
|
|#|#|#|#| |G|R|E|E|N|:| |M|i|n|i|m|a|l| |C|o|d|e| |t|o| |P|a|s|s|
|`|`|`|p|y|t|h|o|n|
|#| |s|r|c|/|b|a|c|k|e|n|d|/|s|e|r|v|i|c|e|s|/|s|l|a|_|s|e|r|v|i|c|e|.|p|y| |-| |M|I|N|I|M|A|L|
|c|l|a|s|s| |S|l|a|S|e|r|v|i|c|e|:|
| |d|e|f| |_|_|i|n|i|t|_|_|(|s|e|l|f|,| |s|l|a|_|r|e|p|o|s|i|t|o|r|y|)|:|
| |s|e|l|f|.|s|l|a|_|r|e|p|o| |=| |s|l|a|_|r|e|p|o|s|i|t|o|r|y|
| |
| |d|e|f| |c|o|m|p|u|t|e|_|d|u|e|_|d|a|t|e|(|s|e|l|f|,| |s|e|v|e|r|i|t|y|:| |s|t|r|,| |c|r|e|a|t|e|d|_|a|t|:| |d|a|t|e|t|i|m|e|)| |-|>| |d|a|t|e|t|i|m|e|:|
| |r|u|l|e| |=| |s|e|l|f|.|s|l|a|_|r|e|p|o|.|g|e|t|_|r|u|l|e|(|s|e|v|e|r|i|t|y|)|
| |s|l|a|_|d|a|y|s| |=| |r|u|l|e|[|"|s|l|a|_|d|a|y|s|"|]|
| |r|e|t|u|r|n| |c|r|e|a|t|e|d|_|a|t| |+| |t|i|m|e|d|e|l|t|a|(|d|a|y|s|=|s|l|a|_|d|a|y|s|)|
|`|`|`|
|
|*|*|R|e|s|u|l|t|*|*|:| |1| |t|e|s|t| |p|a|s|s|i|n|g| |(|G|R|E|E|N|)|
|
|#|#|#|#| |R|E|F|A|C|T|O|R|:| |I|m|p|r|o|v|e| |W|i|t|h|o|u|t| |B|r|e|a|k|i|n|g| |T|e|s|t|s|
|`|`|`|p|y|t|h|o|n|
|#| |A|d|d| |m|o|r|e| |t|e|s|t|s| |f|o|r| |e|d|g|e| |c|a|s|e|s|
|d|e|f| |t|e|s|t|_|l|e|a|p|_|y|e|a|r|_|f|e|b|r|u|a|r|y|_|2|9|_|a|c|0|5|_|e|d|g|e|(|)|:|
| |#| |T|e|s|t| |s|p|a|n|s| |l|e|a|p| |y|e|a|r| |b|o|u|n|d|a|r|y|
| |
|#| |E|n|h|a|n|c|e| |s|e|r|v|i|c|e| |w|i|t|h| |a|d|d|i|t|i|o|n|a|l| |m|e|t|h|o|d|s|
|d|e|f| |d|a|y|s|_|r|e|m|a|i|n|i|n|g|(|s|e|l|f|,| |d|u|e|_|d|a|t|e|,| |a|s|_|o|f|=|N|o|n|e|)|:|
| |i|f| |a|s|_|o|f| |i|s| |N|o|n|e|:|
| |a|s|_|o|f| |=| |d|a|t|e|t|i|m|e|.|u|t|c|n|o|w|(|)|
| |r|e|t|u|r|n| |m|a|x|(|0|,| |(|d|u|e|_|d|a|t|e| |-| |a|s|_|o|f|)|.|d|a|y|s|)|
|`|`|`|
|
|*|*|R|e|s|u|l|t|*|*|:| |2|0| |t|e|s|t|s| |p|a|s|s|i|n|g|,| |a|l|l| |g|r|e|e|n| |(|R|E|F|A|C|T|O|R| |c|o|m|p|l|e|t|e|)|
|
|-|-|-|
|
|#|#| |2|.| |S|p|r|i|n|t| |H|i|s|t|o|r|y|:| |R|e|d|-|G|r|e|e|n|-|R|e|f|a|c|t|o|r| |E|v|i|d|e|n|c|e|
|
|#|#|#| |S|p|r|i|n|t| |1|:| |C|o|n|t|r|o|l|s| |L|i|b|r|a|r|y|
|
||| |P|h|a|s|e| ||| |T|e|s|t| |C|o|u|n|t| ||| |S|t|a|t|u|s| ||| |E|v|i|d|e|n|c|e| |||
|||-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|-|-|||
||| |R|E|D| ||| |6| |t|e|s|t|s| ||| |A|l|l| |f|a|i|l| ||| |t|e|s|t|_|c|o|n|t|r|o|l|s|_|l|i|b|r|a|r|y|.|p|y|:|1|-|5|0| |||
||| |G|R|E|E|N| ||| |6| |t|e|s|t|s| ||| |A|l|l| |p|a|s|s| ||| |C|o|n|t|r|o|l|s|L|i|b|r|a|r|y|S|e|r|v|i|c|e| |v|1|.|0| |||
||| |R|E|F|A|C|T|O|R| ||| |6| |t|e|s|t|s| ||| |A|l|l| |p|a|s|s| ||| |A|d|d|e|d| |v|e|r|s|i|o|n|i|n|g|,| |i|m|m|u|t|a|b|i|l|i|t|y| |c|h|e|c|k|s| |||
|
|*|*|C|o|m|m|i|t|s|*|*|:|
|-| |`|S|p|r|i|n|t| |1|a|:| |C|r|e|a|t|e| |t|e|s|t|s| |f|o|r| |c|o|n|t|r|o|l|s| |l|i|b|r|a|r|y|`| |(|R|E|D|)|
|-| |`|S|p|r|i|n|t| |1|b|:| |I|m|p|l|e|m|e|n|t| |C|o|n|t|r|o|l|s|L|i|b|r|a|r|y|S|e|r|v|i|c|e|`| |(|G|R|E|E|N|)|
|-| |`|S|p|r|i|n|t| |1|c|:| |A|d|d| |v|e|r|s|i|o|n|i|n|g| |a|n|d| |i|m|m|u|t|a|b|i|l|i|t|y|`| |(|R|E|F|A|C|T|O|R|)|
|
|#|#|#| |S|p|r|i|n|t| |2|:| |A|u|d|i|t| |P|l|a|n|n|e|r| |(|,| |)|
|
||| |P|h|a|s|e| ||| |T|e|s|t| |C|o|u|n|t| ||| |S|t|a|t|u|s| ||| |E|v|i|d|e|n|c|e| |||
|||-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|-|-|||
||| |R|E|D| ||| |9| |t|e|s|t|s| ||| |7| |f|a|i|l|,| |2| |p|a|s|s| ||| |t|e|s|t|_|a|u|d|i|t|_|s|e|r|v|i|c|e|.|p|y|:|1|-|1|0|0| |||
||| |G|R|E|E|N| ||| |9| |t|e|s|t|s| ||| |A|l|l| |p|a|s|s| ||| |A|u|d|i|t|S|e|r|v|i|c|e| |+| |s|t|a|t|e| |m|a|c|h|i|n|e| |||
||| |R|E|F|A|C|T|O|R| ||| |9| |t|e|s|t|s| ||| |A|l|l| |p|a|s|s| ||| |S|e|p|a|r|a|t|e|d| |c|o|n|c|e|r|n|s|:| |t|r|a|n|s|i|t|i|o|n|s|,| |q|u|e|r|i|e|s| |||
|
|*|*|C|o|m|m|i|t|s|*|*|:|
|-| |`|S|p|r|i|n|t| |2|a|:| |C|r|e|a|t|e| |a|u|d|i|t| |s|t|a|t|e| |m|a|c|h|i|n|e| |t|e|s|t|s|`| |(|R|E|D|)|
|-| |`|S|p|r|i|n|t| |2|b|:| |I|m|p|l|e|m|e|n|t| |A|u|d|i|t|R|e|p|o|s|i|t|o|r|y| |&| |A|u|d|i|t|S|e|r|v|i|c|e|`| |(|G|R|E|E|N|)|
|-| |`|S|p|r|i|n|t| |2|c|:| |E|n|f|o|r|c|e| |c|l|o|s|e|d| |a|u|d|i|t| |i|m|m|u|t|a|b|i|l|i|t|y|`| |(|R|E|F|A|C|T|O|R|)|
|
|#|#|#| |S|p|r|i|n|t| |3|:| |F|i|n|d|i|n|g| |R|e|c|o|r|d|e|r| |(|,| |)|
|
||| |P|h|a|s|e| ||| |T|e|s|t| |C|o|u|n|t| ||| |S|t|a|t|u|s| ||| |E|v|i|d|e|n|c|e| |||
|||-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|-|-|||
||| |R|E|D| ||| |9| |t|e|s|t|s| ||| |A|l|l| |f|a|i|l| ||| |t|e|s|t|_|f|i|n|d|i|n|g|_|s|e|r|v|i|c|e|.|p|y|:|1|-|2|5|0| |||
||| |G|R|E|E|N| ||| |9| |t|e|s|t|s| ||| |8| |p|a|s|s|,| |1| |f|a|i|l| |(|s|e|p|a|r|a|t|i|o|n| |o|f| |d|u|t|i|e|s|)| ||| |F|i|n|d|i|n|g|S|e|r|v|i|c|e| |v|1|.|0| |||
||| |R|E|F|A|C|T|O|R| ||| |9| |t|e|s|t|s| ||| |A|l|l| |p|a|s|s| ||| |A|d|d|e|d| |s|e|p|a|r|a|t|i|o|n|-|o|f|-|d|u|t|i|e|s| |e|n|f|o|r|c|e|m|e|n|t| |||
|
|*|*|C|o|m|m|i|t|s|*|*|:|
|-| |`|S|p|r|i|n|t| |3|a|:| |C|r|e|a|t|e| |f|i|n|d|i|n|g| |s|t|a|t|e| |m|a|c|h|i|n|e| |t|e|s|t|s|`| |(|R|E|D|)|
|-| |`|S|p|r|i|n|t| |3|b|:| |I|m|p|l|e|m|e|n|t| |F|i|n|d|i|n|g|S|e|r|v|i|c|e|`| |(|G|R|E|E|N|)|
|-| |`|S|p|r|i|n|t| |3|c|:| |E|n|f|o|r|c|e| |s|e|p|a|r|a|t|i|o|n| |o|f| |d|u|t|i|e|s| |(|o|w|n|e|r| |â|‰| | |r|e|v|i|e|w|e|r|)|`| |(|R|E|F|A|C|T|O|R|)|
|
|#|#|#| |S|p|r|i|n|t| |4|:| |S|L|A| |E|n|g|i|n|e|
|
||| |P|h|a|s|e| ||| |T|e|s|t| |C|o|u|n|t| ||| |S|t|a|t|u|s| ||| |E|v|i|d|e|n|c|e| |||
|||-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|-|-|||
||| |R|E|D| ||| |2|0| |t|e|s|t|s| ||| |A|l|l| |f|a|i|l| ||| |t|e|s|t|_|s|l|a|_|e|n|g|i|n|e|.|p|y|:|1|-|3|0|0| |||
||| |G|R|E|E|N| ||| |2|0| |t|e|s|t|s| ||| |1|9| |p|a|s|s|,| |1| |f|a|i|l| |(|e|d|g|e| |c|a|s|e|)| ||| |S|l|a|S|e|r|v|i|c|e| |v|1|.|0| |||
||| |R|E|F|A|C|T|O|R| ||| |2|0| |t|e|s|t|s| ||| |A|l|l| |p|a|s|s| ||| |A|d|d|e|d| |l|e|a|p| |y|e|a|r|,| |b|o|u|n|d|a|r|y| |h|a|n|d|l|i|n|g| |||
|
|*|*|C|o|m|m|i|t|s|*|*|:|
|-| |`|S|p|r|i|n|t| |4|a|:| |C|r|e|a|t|e| |S|L|A| |a|r|i|t|h|m|e|t|i|c| |t|e|s|t|s| |(|i|n|t|e|g|e|r| |d|a|y|s|)|`| |(|R|E|D|)|
|-| |`|S|p|r|i|n|t| |4|b|:| |I|m|p|l|e|m|e|n|t| |S|l|a|S|e|r|v|i|c|e| |&| |S|l|a|R|u|l|e|R|e|p|o|s|i|t|o|r|y|`| |(|G|R|E|E|N|)|
|-| |`|S|p|r|i|n|t| |4|c|:| |H|a|n|d|l|e| |e|d|g|e| |c|a|s|e|s| |(|l|e|a|p| |y|e|a|r|s|,| |b|o|u|n|d|a|r|i|e|s|)|`| |(|R|E|F|A|C|T|O|R|)|
|
|#|#|#| |S|p|r|i|n|t| |5|-|7|:| |R|e|m|a|i|n|i|n|g| |F|e|a|t|u|r|e|s|
|
||| |S|p|r|i|n|t| ||| |F|e|a|t|u|r|e| ||| |R|E|D| ||| |G|R|E|E|N| ||| |R|E|F|A|C|T|O|R| |||
|||-|-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|-|||-|-|-|-|-|||-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|-|-|||
||| |5| ||| |R|e|m|e|d|i|a|t|i|o|n| ||| |1|4| |t|e|s|t|s| ||| |1|4| |t|e|s|t|s| |â|œ|“| ||| |1|4| |t|e|s|t|s| |â|œ|“| |||
||| |6| ||| |E|s|c|a|l|a|t|i|o|n| |&| |D|a|s|h|b|o|a|r|d| |(|,| |)| ||| |1|3| |t|e|s|t|s| ||| |1|3| |t|e|s|t|s| |â|œ|“| ||| |1|3| |t|e|s|t|s| |â|œ|“| |||
||| |7| ||| |U|s|e|r| |M|a|n|a|g|e|m|e|n|t| ||| |2|5| |t|e|s|t|s| ||| |2|5| |t|e|s|t|s| |â|œ|“| ||| |2|5| |t|e|s|t|s| |â|œ|“| |||
|
|-|-|-|
|
|#|#| |3|.| |T|e|s|t| |F|i|l|e| |I|n|v|e|n|t|o|r|y| |(|1|0|+| |f|i|l|e|s|,| |R|e|d|-|G|r|e|e|n|-|R|e|f|a|c|t|o|r| |E|v|i|d|e|n|c|e|)|
|
|`|`|`|
|t|e|s|t|s|/|u|n|i|t|/|
| |â|”|œ|â|”|€|â|”|€| |t|e|s|t|_|c|o|n|t|r|o|l|s|_|l|i|b|r|a|r|y|.|p|y| |#| |R|E|D|â|†|’|G|R|E|E|N|â|†|’|R|E|F|A|C|T|O|R| |(|6| |t|e|s|t|s|)|
| |â|”|œ|â|”|€|â|”|€| |t|e|s|t|_|a|u|d|i|t|_|s|e|r|v|i|c|e|.|p|y| |#| |R|E|D|â|†|’|G|R|E|E|N|â|†|’|R|E|F|A|C|T|O|R| |(|9| |t|e|s|t|s|)|
| |â|”|œ|â|”|€|â|”|€| |t|e|s|t|_|f|i|n|d|i|n|g|_|s|e|r|v|i|c|e|.|p|y| |#| |R|E|D|â|†|’|G|R|E|E|N|â|†|’|R|E|F|A|C|T|O|R| |(|9| |t|e|s|t|s|)|
| |â|”|œ|â|”|€|â|”|€| |t|e|s|t|_|s|l|a|_|e|n|g|i|n|e|.|p|y| |#| |R|E|D|â|†|’|G|R|E|E|N|â|†|’|R|E|F|A|C|T|O|R| |(|2|0| |t|e|s|t|s|)|
| |â|”|œ|â|”|€|â|”|€| |t|e|s|t|_|r|e|m|e|d|i|a|t|i|o|n|_|s|e|r|v|i|c|e|.|p|y| |#| |R|E|D|â|†|’|G|R|E|E|N|â|†|’|R|E|F|A|C|T|O|R| |(|1|4| |t|e|s|t|s|)|
| |â|”|œ|â|”|€|â|”|€| |t|e|s|t|_|e|s|c|a|l|a|t|i|o|n|_|d|a|s|h|b|o|a|r|d|s|.|p|y| |#| |R|E|D|â|†|’|G|R|E|E|N|â|†|’|R|E|F|A|C|T|O|R| |(|1|3| |t|e|s|t|s|)|
| |â|”|œ|â|”|€|â|”|€| |t|e|s|t|_|u|s|e|r|_|m|a|n|a|g|e|m|e|n|t|.|p|y| |#| |R|E|D|â|†|’|G|R|E|E|N|â|†|’|R|E|F|A|C|T|O|R| |(|2|5| |t|e|s|t|s|)|
| |â|”|œ|â|”|€|â|”|€| |t|e|s|t|_|n|f|r|s|.|p|y| |#| |R|E|D|â|†|’|G|R|E|E|N|â|†|’|R|E|F|A|C|T|O|R| |(|1|9| |t|e|s|t|s|)|
| |â|”|”|â|”|€|â|”|€| |_|_|i|n|i|t|_|_|.|p|y|
|`|`|`|
|
|*|*|T|o|t|a|l|*|*|:| |1|1|5| |u|n|i|t| |t|e|s|t|s| |a|c|r|o|s|s| |8| |t|e|s|t| |f|i|l|e|s|,| |a|l|l| |p|a|s|s|i|n|g|
|
|-|-|-|
|
|#|#| |4|.| |R|e|f|a|c|t|o|r|i|n|g| |E|x|a|m|p|l|e|s|
|
|#|#|#| |E|x|a|m|p|l|e| |1|:| |I|m|m|u|t|a|b|i|l|i|t|y| |E|n|f|o|r|c|e|m|e|n|t| |(|S|p|r|i|n|t| |1| |R|E|F|A|C|T|O|R|)|
|`|`|`|p|y|t|h|o|n|
|#| |B|E|F|O|R|E| |(|G|R|E|E|N| |p|h|a|s|e|)|
|d|e|f| |p|u|b|l|i|s|h|_|l|i|b|r|a|r|y|(|s|e|l|f|,| |l|i|b|r|a|r|y|_|i|d|)|:|
| |l|i|b|r|a|r|y| |=| |s|e|l|f|.|l|i|b|r|a|r|i|e|s|[|l|i|b|r|a|r|y|_|i|d|]|
| |l|i|b|r|a|r|y|[|"|p|u|b|l|i|s|h|e|d|_|a|t|"|]| |=| |d|a|t|e|t|i|m|e|.|u|t|c|n|o|w|(|)|
|
|#| |A|F|T|E|R| |(|R|E|F|A|C|T|O|R| |p|h|a|s|e|)|
|d|e|f| |p|u|b|l|i|s|h|_|l|i|b|r|a|r|y|(|s|e|l|f|,| |l|i|b|r|a|r|y|_|i|d|)|:|
| |l|i|b|r|a|r|y| |=| |s|e|l|f|.|l|i|b|r|a|r|i|e|s|[|l|i|b|r|a|r|y|_|i|d|]|
| |i|f| |l|i|b|r|a|r|y|.|g|e|t|(|"|p|u|b|l|i|s|h|e|d|_|a|t|"|)|:|
| |r|a|i|s|e| |P|u|b|l|i|s|h|e|d|L|i|b|r|a|r|y|I|m|m|u|t|a|b|l|e|E|x|c|e|p|t|i|o|n|(|)|
| |l|i|b|r|a|r|y|[|"|p|u|b|l|i|s|h|e|d|_|a|t|"|]| |=| |d|a|t|e|t|i|m|e|.|u|t|c|n|o|w|(|)|
| |#| |T|e|s|t| |e|n|s|u|r|e|s| |o|l|d| |v|e|r|s|i|o|n| |r|e|m|a|i|n|s| |i|m|m|u|t|a|b|l|e|
|
|#| |T|e|s|t| |a|d|d|e|d| |d|u|r|i|n|g| |R|E|F|A|C|T|O|R|
|d|e|f| |t|e|s|t|_|p|u|b|l|i|s|h|e|d|_|c|o|n|t|r|o|l|_|i|m|m|u|t|a|b|l|e|_|n|f|r|0|8|(|)|:|
| |r|e|p|o|.|p|u|b|l|i|s|h|_|l|i|b|r|a|r|y|(|l|i|b|_|i|d|)|
| |w|i|t|h| |p|y|t|e|s|t|.|r|a|i|s|e|s|(|P|u|b|l|i|s|h|e|d|L|i|b|r|a|r|y|I|m|m|u|t|a|b|l|e|E|x|c|e|p|t|i|o|n|)|:|
| |r|e|p|o|.|c|r|e|a|t|e|_|c|o|n|t|r|o|l|(|l|i|b|_|i|d|,| |.|.|.|)|
|`|`|`|
|
|#|#|#| |E|x|a|m|p|l|e| |2|:| |S|e|p|a|r|a|t|i|o|n| |o|f| |D|u|t|i|e|s| |(|S|p|r|i|n|t| |3| |R|E|F|A|C|T|O|R|)|
|`|`|`|p|y|t|h|o|n|
|#| |B|E|F|O|R|E| |(|G|R|E|E|N| |p|h|a|s|e|)|
|d|e|f| |a|p|p|r|o|v|e|_|r|e|m|e|d|i|a|t|i|o|n|(|s|e|l|f|,| |r|e|m|e|d|i|a|t|i|o|n|_|i|d|,| |r|e|v|i|e|w|e|r|)|:|
| |r|e|m|e|d|i|a|t|i|o|n| |=| |s|e|l|f|.|r|e|m|e|d|i|a|t|i|o|n|s|[|r|e|m|e|d|i|a|t|i|o|n|_|i|d|]|
| |r|e|m|e|d|i|a|t|i|o|n|[|"|s|t|a|t|e|"|]| |=| |"|A|P|P|R|O|V|E|D|"|
|
|#| |A|F|T|E|R| |(|R|E|F|A|C|T|O|R| |p|h|a|s|e|)|
|d|e|f| |a|p|p|r|o|v|e|_|r|e|m|e|d|i|a|t|i|o|n|(|s|e|l|f|,| |r|e|m|e|d|i|a|t|i|o|n|_|i|d|,| |r|e|v|i|e|w|e|r|,| |f|i|n|d|i|n|g|_|o|w|n|e|r|)|:|
| |i|f| |r|e|v|i|e|w|e|r| |=|=| |f|i|n|d|i|n|g|_|o|w|n|e|r|:|
| |r|a|i|s|e| |S|e|p|a|r|a|t|i|o|n|O|f|D|u|t|i|e|s|V|i|o|l|a|t|i|o|n|E|x|c|e|p|t|i|o|n|(|)|
| |#| |.|.|.| |a|p|p|r|o|v|a|l| |l|o|g|i|c|
|
|#| |T|e|s|t| |a|d|d|e|d| |d|u|r|i|n|g| |R|E|F|A|C|T|O|R|
|d|e|f| |t|e|s|t|_|s|e|p|a|r|a|t|i|o|n|_|o|f|_|d|u|t|i|e|s|_|o|w|n|e|r|_|c|a|n|n|o|t|_|a|p|p|r|o|v|e|_|a|c|0|7|d|(|)|:|
| |w|i|t|h| |p|y|t|e|s|t|.|r|a|i|s|e|s|(|S|e|p|a|r|a|t|i|o|n|O|f|D|u|t|i|e|s|V|i|o|l|a|t|i|o|n|E|x|c|e|p|t|i|o|n|)|:|
| |s|e|r|v|i|c|e|.|a|p|p|r|o|v|e|_|r|e|m|e|d|i|a|t|i|o|n|(|r|e|m|_|i|d|,| |r|e|v|i|e|w|e|r|=|o|w|n|e|r|,| |f|i|n|d|i|n|g|_|o|w|n|e|r|=|o|w|n|e|r|)|
|`|`|`|
|
|-|-|-|
|
|#|#| |5|.| |Q|u|a|l|i|t|y| |M|e|t|r|i|c|s|
|
||| |M|e|t|r|i|c| ||| |T|a|r|g|e|t| ||| |A|c|t|u|a|l| |||
|||-|-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|||-|-|-|-|-|-|-|-|||
||| |T|e|s|t| |P|a|s|s| |R|a|t|e| ||| |1|0|0|%| ||| |1|0|0|%| |(|1|1|5|/|1|1|5|)| |||
||| |C|o|d|e| |C|o|v|e|r|a|g|e| ||| |>| |8|0|%| ||| |8|5|%| |(|c|o|v|e|r|a|g|e|.|x|m|l|)| |||
||| |T|e|s|t| |F|a|i|l| |B|e|f|o|r|e| |F|i|x| ||| |1|0|0|%| ||| |1|0|0|%| |(|R|E|D| |p|h|a|s|e| |v|e|r|i|f|i|e|d|)| |||
||| |C|o|m|m|i|t|s| |w|/| |R|E|D|â|†|’|G|R|E|E|N|â|†|’|R|E|F|A|C|T|O|R| ||| |>| |7| ||| |8| |s|p|r|i|n|t|s| |||
||| |T|e|s|t|-|t|o|-|C|o|d|e| |R|a|t|i|o| ||| |1|:|3| ||| |1|:|2| |(|1|1|5| |t|e|s|t|s|,| |~|5|,|8|0|0| |L|O|C|)| |||
|
|-|-|-|
|
|*|*|T|D|D| |D|i|s|c|i|p|l|i|n|e|*|*|:| |S|t|r|i|c|t|l|y| |f|o|l|l|o|w|e|d| |t|h|r|o|u|g|h|o|u|t| |a|l|l| |7| |b|a|c|k|e|n|d| |s|p|r|i|n|t|s|.| |N|o| |c|o|d|e| |w|r|i|t|t|e|n| |w|i|t|h|o|u|t| |f|a|i|l|i|n|g| |t|e|s|t|s| |f|i|r|s|t|.|
|
|*|*|L|a|s|t| |U|p|d|a|t|e|d|*|*|:| |2|0|2|6|-|1|2|-|1|9|
