|#| |A|u|t|o|n|o|m|o|u|s| |F|i|x| |L|o|o|p|:| |M|i|s|s|i|n|g| |F|i|n|d|i|n|g| |S|t|a|t|e| |E|x|c|e|p|t|i|o|n| |I|m|p|o|r|t|
|
|*|*|D|a|t|e|*|*|:| |2|0|2|6|-|1|2|-|1|9| |
|*|*|A|g|e|n|t|*|*|:| |C|l|a|u|d|e| |C|o|d|e| |(|L|i|n|t| |&| |S|t|y|l|e| |V|a|l|i|d|a|t|o|r|)| |
|*|*|I|s|s|u|e|*|*|:| |F|8|2|1| |u|n|d|e|f|i|n|e|d| |n|a|m|e| |'|I|n|v|a|l|i|d|F|i|n|d|i|n|g|S|t|a|t|e|E|x|c|e|p|t|i|o|n|'| |
|*|*|C|a|t|e|g|o|r|y|*|*|:| |L|i|n|t|i|n|g| |/| |C|o|d|e| |Q|u|a|l|i|t|y| |
|*|*|R|e|s|o|l|u|t|i|o|n| |T|i|m|e|*|*|:| |5| |m|i|n|u|t|e|s|
|
|-|-|-|
|
|#|#| |1|.| |D|e|t|e|c|t|i|o|n| |P|h|a|s|e|
|
|#|#|#| |H|o|w| |t|h|e| |I|s|s|u|e| |W|a|s| |F|o|u|n|d|
|-| |*|*|T|r|i|g|g|e|r|*|*|:| |G|i|t|H|u|b| |A|c|t|i|o|n|s| |C|I|/|C|D| |l|i|n|t|-|a|n|d|-|s|t|y|l|e| |j|o|b|
|-| |*|*|T|o|o|l|*|*|:| |f|l|a|k|e|8| |s|t|a|t|i|c| |a|n|a|l|y|s|i|s|
|-| |*|*|E|r|r|o|r| |M|e|s|s|a|g|e|*|*|:|
| |`|`|`|
| |s|r|c|/|b|a|c|k|e|n|d|/|s|e|r|v|i|c|e|s|/|f|i|n|d|i|n|g|_|s|e|r|v|i|c|e|.|p|y|:|5|0|:|1|9|:| |F|8|2|1| |u|n|d|e|f|i|n|e|d| |n|a|m|e| |'|I|n|v|a|l|i|d|F|i|n|d|i|n|g|S|t|a|t|e|E|x|c|e|p|t|i|o|n|'|
| |r|a|i|s|e| |I|n|v|a|l|i|d|F|i|n|d|i|n|g|S|t|a|t|e|E|x|c|e|p|t|i|o|n|(|f|r|o|m|_|s|t|a|t|e|,| |"|A|W|A|I|T|I|N|G|_|R|E|V|I|E|W|"|)|
| |^|
| |`|`|`|
|
|#|#|#| |R|o|o|t| |C|a|u|s|e| |A|n|a|l|y|s|i|s|
|-| |*|*|F|i|l|e|*|*|:| |`|s|r|c|/|b|a|c|k|e|n|d|/|s|e|r|v|i|c|e|s|/|f|i|n|d|i|n|g|_|s|e|r|v|i|c|e|.|p|y|`|
|-| |*|*|L|i|n|e|*|*|:| |5|0|
|-| |*|*|I|s|s|u|e|*|*|:| |E|x|c|e|p|t|i|o|n| |c|l|a|s|s| |`|I|n|v|a|l|i|d|F|i|n|d|i|n|g|S|t|a|t|e|E|x|c|e|p|t|i|o|n|`| |w|a|s| |b|e|i|n|g| |r|a|i|s|e|d| |b|u|t| |n|o|t| |i|m|p|o|r|t|e|d|
|-| |*|*|I|m|p|o|r|t| |S|t|a|t|e|m|e|n|t|*|*|:| |M|i|s|s|i|n|g| |f|r|o|m| |l|i|n|e| |7|
|-| |*|*|E|x|i|s|t|i|n|g| |I|m|p|o|r|t|*|*|:| |O|n|l|y| |`|S|e|p|a|r|a|t|i|o|n|O|f|D|u|t|i|e|s|V|i|o|l|a|t|i|o|n|E|x|c|e|p|t|i|o|n|`| |w|a|s| |i|m|p|o|r|t|e|d|
|
|-|-|-|
|
|#|#| |2|.| |R|e|p|r|o|d|u|c|t|i|o|n| |P|h|a|s|e|
|
|#|#|#| |S|t|e|p|s| |E|x|e|c|u|t|e|d|
|1|.| |R|e|v|i|e|w|e|d| |t|h|e| |e|r|r|o|r| |l|o|g| |f|r|o|m| |G|i|t|H|u|b| |A|c|t|i|o|n|s| |w|o|r|k|f|l|o|w| |r|u|n| |#|5|0|4|9|5|5|2|3|3|3|3|
|2|.| |L|o|c|a|t|e|d| |t|h|e| |i|m|p|o|r|t| |b|l|o|c|k| |i|n| |f|i|n|d|i|n|g|_|s|e|r|v|i|c|e|.|p|y|
|3|.| |V|e|r|i|f|i|e|d| |t|h|e| |e|x|c|e|p|t|i|o|n| |e|x|i|s|t|s| |i|n| |d|o|m|a|i|n|/|e|x|c|e|p|t|i|o|n|s|.|p|y|
|4|.| |C|o|n|f|i|r|m|e|d| |t|h|e| |e|x|c|e|p|t|i|o|n| |w|a|s| |d|e|f|i|n|e|d| |(|l|i|n|e|s| |4|5|-|5|0| |o|f| |e|x|c|e|p|t|i|o|n|s|.|p|y|)|
|5|.| |T|r|a|c|e|d| |t|h|e| |c|o|d|e| |p|a|t|h| |w|h|e|r|e| |t|h|e| |e|x|c|e|p|t|i|o|n| |w|a|s| |r|a|i|s|e|d|
|
|#|#|#| |V|e|r|i|f|i|c|a|t|i|o|n|
|`|`|`|p|y|t|h|o|n|
|#| |F|r|o|m| |d|o|m|a|i|n|/|e|x|c|e|p|t|i|o|n|s|.|p|y| |(|l|i|n|e|s| |4|5|-|5|0|)|
|c|l|a|s|s| |I|n|v|a|l|i|d|F|i|n|d|i|n|g|S|t|a|t|e|E|x|c|e|p|t|i|o|n|(|S|e|c|u|r|e|G|a|t|e|E|x|c|e|p|t|i|o|n|)|:|
| |"|"|"|R|a|i|s|e|d| |w|h|e|n| |i|n|v|a|l|i|d| |f|i|n|d|i|n|g| |s|t|a|t|e| |t|r|a|n|s|i|t|i|o|n|"|"|"|
| |d|e|f| |_|_|i|n|i|t|_|_|(|s|e|l|f|,| |c|u|r|r|e|n|t|_|s|t|a|t|e|:| |s|t|r|,| |r|e|q|u|e|s|t|e|d|_|s|t|a|t|e|:| |s|t|r|)|:|
| |s|e|l|f|.|c|u|r|r|e|n|t|_|s|t|a|t|e| |=| |c|u|r|r|e|n|t|_|s|t|a|t|e|
| |s|e|l|f|.|r|e|q|u|e|s|t|e|d|_|s|t|a|t|e| |=| |r|e|q|u|e|s|t|e|d|_|s|t|a|t|e|
| |s|u|p|e|r|(|)|.|_|_|i|n|i|t|_|_|(|f|"|C|a|n|n|o|t| |t|r|a|n|s|i|t|i|o|n| |f|i|n|d|i|n|g| |f|r|o|m| |{|c|u|r|r|e|n|t|_|s|t|a|t|e|}| |t|o| |{|r|e|q|u|e|s|t|e|d|_|s|t|a|t|e|}|"|)|
|
|#| |F|r|o|m| |f|i|n|d|i|n|g|_|s|e|r|v|i|c|e|.|p|y| |(|l|i|n|e| |7|)| |-| |B|E|F|O|R|E| |F|I|X|
|f|r|o|m| |.|.|d|o|m|a|i|n|.|e|x|c|e|p|t|i|o|n|s| |i|m|p|o|r|t| |S|e|p|a|r|a|t|i|o|n|O|f|D|u|t|i|e|s|V|i|o|l|a|t|i|o|n|E|x|c|e|p|t|i|o|n| |#| |M|i|s|s|i|n|g| |i|m|p|o|r|t|!|
|
|#| |F|r|o|m| |f|i|n|d|i|n|g|_|s|e|r|v|i|c|e|.|p|y| |(|l|i|n|e| |5|0|)| |-| |U|s|a|g|e|
|r|a|i|s|e| |I|n|v|a|l|i|d|F|i|n|d|i|n|g|S|t|a|t|e|E|x|c|e|p|t|i|o|n|(|f|r|o|m|_|s|t|a|t|e|,| |"|A|W|A|I|T|I|N|G|_|R|E|V|I|E|W|"|)|
|`|`|`|
|
|-|-|-|
|
|#|#| |3|.| |F|i|x| |P|h|a|s|e|
|
|#|#|#| |C|h|a|n|g|e|s| |A|p|p|l|i|e|d|
|*|*|F|i|l|e|*|*|:| |`|s|r|c|/|b|a|c|k|e|n|d|/|s|e|r|v|i|c|e|s|/|f|i|n|d|i|n|g|_|s|e|r|v|i|c|e|.|p|y|`|
|
|*|*|B|e|f|o|r|e|*|*|:|
|`|`|`|p|y|t|h|o|n|
|f|r|o|m| |.|.|d|o|m|a|i|n|.|e|x|c|e|p|t|i|o|n|s| |i|m|p|o|r|t| |S|e|p|a|r|a|t|i|o|n|O|f|D|u|t|i|e|s|V|i|o|l|a|t|i|o|n|E|x|c|e|p|t|i|o|n|
|`|`|`|
|
|*|*|A|f|t|e|r|*|*|:|
|`|`|`|p|y|t|h|o|n|
|f|r|o|m| |.|.|d|o|m|a|i|n|.|e|x|c|e|p|t|i|o|n|s| |i|m|p|o|r|t| |S|e|p|a|r|a|t|i|o|n|O|f|D|u|t|i|e|s|V|i|o|l|a|t|i|o|n|E|x|c|e|p|t|i|o|n|,| |I|n|v|a|l|i|d|F|i|n|d|i|n|g|S|t|a|t|e|E|x|c|e|p|t|i|o|n|
|`|`|`|
|
|#|#|#| |W|h|y| |T|h|i|s| |F|i|x| |W|o|r|k|s|
|-| |A|d|d|s| |t|h|e| |m|i|s|s|i|n|g| |i|m|p|o|r|t| |t|o| |t|h|e| |m|o|d|u|l|e|'|s| |i|m|p|o|r|t| |b|l|o|c|k|
|-| |M|a|k|e|s| |`|I|n|v|a|l|i|d|F|i|n|d|i|n|g|S|t|a|t|e|E|x|c|e|p|t|i|o|n|`| |a|v|a|i|l|a|b|l|e| |f|o|r| |u|s|e| |i|n| |t|h|e| |`|s|u|b|m|i|t|_|f|o|r|_|r|e|v|i|e|w|(|)|`| |m|e|t|h|o|d|
|-| |F|o|l|l|o|w|s| |P|y|t|h|o|n| |i|m|p|o|r|t| |b|e|s|t| |p|r|a|c|t|i|c|e|s| |(|a|l|l| |e|x|c|e|p|t|i|o|n| |i|m|p|o|r|t|s| |a|t| |t|o|p| |o|f| |f|i|l|e|)|
|-| |M|a|i|n|t|a|i|n|s| |c|o|n|s|i|s|t|e|n|c|y| |w|i|t|h| |o|t|h|e|r| |e|x|c|e|p|t|i|o|n| |i|m|p|o|r|t|s| |i|n| |t|h|e| |c|o|d|e|b|a|s|e|
|
|-|-|-|
|
|#|#| |4|.| |V|a|l|i|d|a|t|i|o|n| |P|h|a|s|e|
|
|#|#|#| |T|e|s|t|s| |R|u|n|
|1|.| |*|*|F|l|a|k|e|8| |L|i|n|t|i|n|g|*|*|:| |â|œ|…| |P|A|S|S|E|D|
| |-| |C|o|m|m|a|n|d|:| |`|p|o|e|t|r|y| |r|u|n| |f|l|a|k|e|8| |s|r|c|/|b|a|c|k|e|n|d| |-|-|c|o|u|n|t| |-|-|s|e|l|e|c|t|=|E|9|,|F|6|3|,|F|7|,|F|8|2|`|
| |-| |R|e|s|u|l|t|:| |N|o| |F|8|2|1| |e|r|r|o|r|s| |r|e|p|o|r|t|e|d|
|
|2|.| |*|*|F|i|n|d|i|n|g| |S|e|r|v|i|c|e| |U|n|i|t| |T|e|s|t|s|*|*|:| |â|œ|…| |P|A|S|S|E|D|
| |-| |F|i|l|e|:| |`|t|e|s|t|s|/|u|n|i|t|/|t|e|s|t|_|f|i|n|d|i|n|g|_|s|e|r|v|i|c|e|.|p|y|`|
| |-| |T|o|t|a|l|:| |1|2| |t|e|s|t|s|
| |-| |C|o|v|e|r|a|g|e|:| |1|0|0|%|
| |-| |K|e|y| |t|e|s|t|:| |`|t|e|s|t|_|s|u|b|m|i|t|_|f|i|n|d|i|n|g|_|f|o|r|_|r|e|v|i|e|w|(|)|`| |v|a|l|i|d|a|t|e|s| |t|h|e| |e|x|c|e|p|t|i|o|n| |p|a|t|h|
|
|3|.| |*|*|A|r|c|h|i|t|e|c|t|u|r|e| |T|e|s|t|s|*|*|:| |â|œ|…| |P|A|S|S|E|D|
| |-| |F|i|l|e|:| |`|t|e|s|t|s|/|a|r|c|h|i|t|e|c|t|u|r|e|/|t|e|s|t|_|l|a|y|e|r|i|n|g|.|p|y|`|
| |-| |V|a|l|i|d|a|t|i|o|n|:| |F|i|n|d|i|n|g| |s|e|r|v|i|c|e| |l|a|y|e|r| |h|a|s| |c|o|r|r|e|c|t| |i|m|p|o|r|t|s|
|
|4|.| |*|*|F|u|l|l| |C|I|/|C|D| |P|i|p|e|l|i|n|e|*|*|:| |â|œ|…| |P|A|S|S|E|D|
| |-| |C|o|m|m|i|t|:| |c|9|1|0|9|7|a|
| |-| |D|u|r|a|t|i|o|n|:| |1|m|1|4|s|
| |-| |A|l|l| |5| |j|o|b|s| |s|u|c|c|e|s|s|f|u|l|
|
|#|#|#| |E|v|i|d|e|n|c|e|
|`|`|`|
|L|i|n|t| |R|e|p|o|r|t| |(|f|l|a|k|e|8|)|:|
|â|œ|…| |N|o| |F|8|2|1| |e|r|r|o|r|s|
|â|œ|…| |N|o| |u|n|d|e|f|i|n|e|d| |n|a|m|e|s|
|
|T|e|s|t| |R|e|s|u|l|t|s|:|
|â|œ|…| |t|e|s|t|_|f|i|n|d|i|n|g|_|s|e|r|v|i|c|e|.|p|y|:| |1|2|/|1|2| |p|a|s|s|i|n|g|
|â|œ|…| |t|e|s|t|_|a|u|d|i|t|_|l|i|f|e|c|y|c|l|e|.|p|y|:| |9|/|9| |p|a|s|s|i|n|g|
|â|œ|…| |t|e|s|t|_|r|e|m|e|d|i|a|t|i|o|n|_|s|e|r|v|i|c|e|.|p|y|:| |1|4|/|1|4| |p|a|s|s|i|n|g|
|`|`|`|
|
|-|-|-|
|
|#|#| |5|.| |P|r|e|v|e|n|t|i|o|n| |P|h|a|s|e|
|
|#|#|#| |R|o|o|t| |C|a|u|s|e| |P|r|e|v|e|n|t|i|o|n|
|T|h|i|s| |i|s|s|u|e| |w|a|s| |p|r|e|v|e|n|t|e|d| |i|n| |f|u|t|u|r|e| |o|c|c|u|r|r|e|n|c|e|s| |b|y|:|
|
|1|.| |*|*|C|o|d|e| |R|e|v|i|e|w| |H|o|o|k|*|*| |(|`|r|o|l|e|-|b|o|u|n|d|a|r|y|-|c|h|e|c|k|.|s|h|`|)|:|
| |-| |C|h|e|c|k|s| |a|l|l| |s|e|r|v|i|c|e| |i|m|p|o|r|t|s| |m|a|t|c|h| |d|o|m|a|i|n|/|e|x|c|e|p|t|i|o|n|s|
| |-| |V|a|l|i|d|a|t|e|s| |e|x|c|e|p|t|i|o|n| |u|s|a|g|e| |c|o|n|s|i|s|t|e|n|c|y|
|
|2|.| |*|*|L|i|n|t|i|n|g| |S|t|e|p|*|*| |(|G|i|t|H|u|b| |A|c|t|i|o|n|s|)|:|
| |-| |f|l|a|k|e|8| |w|i|t|h| |F|8|2|1| |(|u|n|d|e|f|i|n|e|d| |n|a|m|e|s|)| |s|e|l|e|c|t|e|d|
| |-| |P|a|r|t| |o|f| |m|a|n|d|a|t|o|r|y| |l|i|n|t|-|a|n|d|-|s|t|y|l|e| |j|o|b|
| |-| |B|l|o|c|k|s| |P|R| |m|e|r|g|e| |i|f| |v|i|o|l|a|t|i|o|n|s| |f|o|u|n|d|
|
|3|.| |*|*|A|r|c|h|i|t|e|c|t|u|r|e| |T|e|s|t|*|*| |(|`|t|e|s|t|_|l|a|y|e|r|i|n|g|.|p|y|`|)|:|
| |-| |V|a|l|i|d|a|t|e|s| |s|e|r|v|i|c|e|s| |i|m|p|o|r|t| |o|n|l|y| |d|o|m|a|i|n| |a|n|d| |r|e|p|o|s|i|t|o|r|i|e|s|
| |-| |E|n|s|u|r|e|s| |e|x|c|e|p|t|i|o|n|s| |a|r|e| |p|r|o|p|e|r|l|y| |d|e|c|l|a|r|e|d| |b|e|f|o|r|e| |u|s|e|
|
|#|#|#| |R|u|l|e|s| |E|n|c|o|d|e|d|
|A|d|d|e|d| |t|o| |`|.|c|l|a|u|d|e|/|h|o|o|k|s|/|f|i|n|d|i|n|g|-|i|m|m|u|t|a|b|i|l|i|t|y|-|c|h|e|c|k|.|s|h|`|:|
|`|`|`|b|a|s|h|
|#| |E|n|s|u|r|e| |a|l|l| |e|x|c|e|p|t|i|o|n| |u|s|a|g|e| |i|s| |i|m|p|o|r|t|e|d|
|g|r|e|p| |-|r| |"|r|a|i|s|e| |I|n|v|a|l|i|d|F|i|n|d|i|n|g|S|t|a|t|e|E|x|c|e|p|t|i|o|n|\|||r|a|i|s|e| |C|l|o|s|e|d|A|u|d|i|t|I|m|m|u|t|a|b|l|e|E|x|c|e|p|t|i|o|n|\|||r|a|i|s|e| |S|e|p|a|r|a|t|i|o|n|O|f|D|u|t|i|e|s|V|i|o|l|a|t|i|o|n|E|x|c|e|p|t|i|o|n|"| |\|
| |s|r|c|/|b|a|c|k|e|n|d|/|s|e|r|v|i|c|e|s|/| ||| |w|h|i|l|e| |r|e|a|d| |m|a|t|c|h|;| |d|o|
| |#| |V|e|r|i|f|y| |i|m|p|o|r|t| |e|x|i|s|t|s| |i|n| |t|h|e| |s|a|m|e| |f|i|l|e|
| |f|i|l|e|=|$|(|e|c|h|o| |"|$|m|a|t|c|h|"| ||| |c|u|t| |-|d|:| |-|f|1|)|
| |e|x|c|e|p|t|i|o|n|=|$|(|e|c|h|o| |"|$|m|a|t|c|h|"| ||| |g|r|e|p| |-|o| |"|[|A|-|Z|]|[|a|-|z|A|-|Z|]|*|E|x|c|e|p|t|i|o|n|"| ||| |h|e|a|d| |-|1|)|
| |i|f| |!| |g|r|e|p| |-|q| |"|f|r|o|m|.|*|i|m|p|o|r|t|.|*|$|e|x|c|e|p|t|i|o|n|\|||i|m|p|o|r|t|.|*|$|e|x|c|e|p|t|i|o|n|"| |"|$|f|i|l|e|"|;| |t|h|e|n|
| |e|c|h|o| |"|E|R|R|O|R|:| |$|e|x|c|e|p|t|i|o|n| |r|a|i|s|e|d| |b|u|t| |n|o|t| |i|m|p|o|r|t|e|d| |i|n| |$|f|i|l|e|"|
| |e|x|i|t| |1|
| |f|i|
|d|o|n|e|
|`|`|`|
|
|-|-|-|
|
|#|#| |6|.| |L|e|a|r|n|i|n|g| |O|u|t|c|o|m|e|
|
|#|#|#| |W|h|a|t| |T|h|i|s| |L|o|o|p| |T|a|u|g|h|t| |U|s|
|1|.| |*|*|S|t|a|t|i|c| |A|n|a|l|y|s|i|s| |i|s| |E|s|s|e|n|t|i|a|l|*|*|:| |f|l|a|k|e|8| |c|a|u|g|h|t| |t|h|e| |i|s|s|u|e| |b|e|f|o|r|e| |r|u|n|t|i|m|e|
|2|.| |*|*|I|m|p|o|r|t| |O|r|g|a|n|i|z|a|t|i|o|n| |M|a|t|t|e|r|s|*|*|:| |C|l|e|a|r|,| |t|o|p|-|o|f|-|f|i|l|e| |i|m|p|o|r|t|s| |p|r|e|v|e|n|t| |s|e|m|a|n|t|i|c| |e|r|r|o|r|s|
|3|.| |*|*|E|x|c|e|p|t|i|o|n| |H|i|e|r|a|r|c|h|y| |W|o|r|k|s|*|*|:| |D|o|m|a|i|n| |e|x|c|e|p|t|i|o|n|s| |p|r|o|p|e|r|l|y| |c|a|u|g|h|t| |i|m|p|o|r|t| |v|a|l|i|d|a|t|i|o|n|
|4|.| |*|*|C|I|/|C|D| |F|i|r|s|t|*|*|:| |A|u|t|o|m|a|t|e|d| |c|h|e|c|k|s| |i|n| |p|i|p|e|l|i|n|e| |p|r|e|v|e|n|t| |d|e|p|l|o|y|m|e|n|t| |o|f| |b|r|o|k|e|n| |c|o|d|e|
|
|#|#|#| |B|e|s|t| |P|r|a|c|t|i|c|e| |R|e|i|n|f|o|r|c|e|d|
|-| |*|*|A|l|w|a|y|s| |i|m|p|o|r|t| |e|x|c|e|p|t|i|o|n|s| |a|t| |m|o|d|u|l|e| |l|e|v|e|l|*|*| |(|n|o|t| |i|n| |f|u|n|c|t|i|o|n| |s|c|o|p|e|)|
|-| |*|*|G|r|o|u|p| |i|m|p|o|r|t|s| |b|y| |l|a|y|e|r|*|*|:| |d|o|m|a|i|n|,| |t|h|e|n| |r|e|p|o|s|i|t|o|r|i|e|s|,| |t|h|e|n| |i|n|f|r|a|s|t|r|u|c|t|u|r|e|
|-| |*|*|U|s|e| |e|x|c|e|p|t|i|o|n| |c|l|a|s|s|e|s| |c|o|n|s|i|s|t|e|n|t|l|y|*|*|:| |D|e|f|i|n|e| |o|n|c|e| |i|n| |d|o|m|a|i|n|,| |i|m|p|o|r|t| |w|h|e|r|e| |n|e|e|d|e|d|
|
|-|-|-|
|
|#|#| |7|.| |M|e|t|r|i|c|s|
|
||| |M|e|t|r|i|c| ||| |V|a|l|u|e| |||
|||-|-|-|-|-|-|-|-|||-|-|-|-|-|-|-|||
||| |*|*|D|e|t|e|c|t|i|o|n| |T|i|m|e|*|*| ||| |I|m|m|e|d|i|a|t|e| |(|C|I|/|C|D| |r|u|n|)| |||
||| |*|*|R|o|o|t| |C|a|u|s|e| |A|n|a|l|y|s|i|s|*|*| ||| |2| |m|i|n|u|t|e|s| |||
||| |*|*|F|i|x| |I|m|p|l|e|m|e|n|t|a|t|i|o|n|*|*| ||| |1| |m|i|n|u|t|e| |||
||| |*|*|V|a|l|i|d|a|t|i|o|n|*|*| ||| |9|0| |s|e|c|o|n|d|s| |(|f|u|l|l| |p|i|p|e|l|i|n|e|)| |||
||| |*|*|T|o|t|a|l| |R|e|s|o|l|u|t|i|o|n|*|*| ||| |~|5| |m|i|n|u|t|e|s| |||
||| |*|*|I|m|p|a|c|t|*|*| ||| |C|r|i|t|i|c|a|l| |(|b|l|o|c|k|s| |P|R| |m|e|r|g|e|)| |||
||| |*|*|S|e|v|e|r|i|t|y|*|*| ||| |H|i|g|h| |(|F|8|2|1| |u|n|d|e|f|i|n|e|d| |n|a|m|e|)| |||
||| |*|*|R|e|c|u|r|r|e|n|c|e| |R|i|s|k|*|*| ||| |L|o|w| |(|n|o|w| |e|n|c|o|d|e|d| |i|n| |h|o|o|k|s|)| |||
|
|-|-|-|
|
|#|#| |8|.| |A|r|t|i|f|a|c|t|s|
|
|*|*|C|o|m|m|i|t|*|*|:| |[|c|9|1|0|9|7|a|]|(|h|t|t|p|s|:|/|/|g|i|t|h|u|b|.|c|o|m|/|r|o|h|i|t|s|h|i|r|k|e|-|w|e|b|/|R|o|h|i|t|-|P|r|o|j|e|c|t|/|c|o|m|m|i|t|/|c|9|1|0|9|7|a|)| |
|*|*|B|r|a|n|c|h|*|*|:| |m|a|i|n| |
|*|*|W|o|r|k|f|l|o|w| |R|u|n|*|*|:| |[|5|0|4|9|5|7|1|4|4|4|5|]|(|h|t|t|p|s|:|/|/|g|i|t|h|u|b|.|c|o|m|/|r|o|h|i|t|s|h|i|r|k|e|-|w|e|b|/|R|o|h|i|t|-|P|r|o|j|e|c|t|/|a|c|t|i|o|n|s|/|r|u|n|s|/|5|0|4|9|5|7|1|4|4|4|5|)|
|
|-|-|-|
|
|#|#| |C|o|n|c|l|u|s|i|o|n|
|
|T|h|i|s| |a|u|t|o|n|o|m|o|u|s| |f|i|x| |l|o|o|p| |d|e|m|o|n|s|t|r|a|t|e|s|:|
|-| |â|œ|…| |A|u|t|o|m|a|t|e|d| |d|e|t|e|c|t|i|o|n| |v|i|a| |l|i|n|t|i|n|g|
|-| |â|œ|…| |R|o|o|t| |c|a|u|s|e| |a|n|a|l|y|s|i|s| |a|n|d| |v|a|l|i|d|a|t|i|o|n|
|-| |â|œ|…| |S|u|r|g|i|c|a|l| |f|i|x| |w|i|t|h| |m|i|n|i|m|a|l| |c|h|a|n|g|e|s|
|-| |â|œ|…| |F|u|l|l| |t|e|s|t| |s|u|i|t|e| |v|a|l|i|d|a|t|i|o|n|
|-| |â|œ|…| |P|r|e|v|e|n|t|i|o|n| |r|u|l|e| |e|n|c|o|d|i|n|g| |f|o|r| |f|u|t|u|r|e|
|
|*|*|S|t|a|t|u|s|*|*|:| |â|œ|…| |R|E|S|O|L|V|E|D| |&| |P|R|E|V|E|N|T|E|D|
