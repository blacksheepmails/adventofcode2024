import re



mul_pattern = 'mul\((\d{1,3}),(\d{1,3})\)'


def get_input():
    return "do():+<-,mul(854,484)]$'(~select(229,111) '#when(793,632)mul(732,170)-mulwhy())who(759,347)%$,;who()when()%mul(957,812)~when():(select()> (&)mul(573,961)what()what()#!)(where()[mul(99,37):why()(mul(297,734!-+mul(333,746)#?where():mul(60,228)#{)!who()%mul(89,999)])(>?why();^mul(359,707)*;select()mul(116,922)when():%[/who()*mul(320,991)*+mul(493,591)-/}$mul(91,783)what()*%#^mul(806,374)where():[mul(958,335)-&&!from()$''mul(281who()*when()?%what(580,440)][+what()mul(509,540)+select()when()select(56,885)why(376,584);'mul(217,966)when()<@^+$,why()[mul(247,428)%,select()~mul(138,420)--mul(476,605){?mul(468,911)>!do()mul(255,269){who()%select()who()select()mul(36,834)!when(562,637)-@?select(933,67)how()[mul(739,400):what()]}*(mul(694,323)!^]mul(454,448)what(){>@;mul(272,610)mul(738,477);~ )from()$mul(876,457)); ;/+][from()<mul(259,75),>))when()#mul(483,391)'}where()'when(609,88)from(),@why();mul(153,986)%mul(591,201)mul(738,458)select()<-<#mul(773 -?what()select()[$when()where()mul(5,483)<%[mul(499,582)~mul(163,315)what()select()mul(402,163}mul(948,693)select()mul(831,988)'}(~<do()from()when()+what()]!where()+-mul(742,252)mul(71,665)](:when()$*!*mul(305,506)+%why(){~'-mul(611,831)how(729,272)where()what()how()select()where()@&,mul(382,736)>who()mul(446,802)how()mul(774,486)&%what()select();),^~>mul(755,126))where()mul(961,642)mul]]~when()from():'mul(858,593)why()><)mul(928,842)-)[mul(263,295)(@what()};, @mul(105,256)-#/>what()%mul(712,214)select()(from()mul(502,844)][(why()+(mul(321,154){what()[+why()mul(823,327),[when()#mul(340,443){'mul(96,564)when()what()/mul(851,26)mul(207,207)$where()##~?-why()^mul(675,26)<:%from()*!mul(327,650) mul(259,233)[(!mul(988,958)*,~~mul(251,348)what()+mul(914,701)/from()})<(^mul(787,646)?-?*what(579,540)select()mul(651,39)&#[+}*'^{mul(341,73):<!-mul(471,980),}&when()[<mul!$&/?)from()&select(),"
    with open('day_three_input.txt','r') as file:
        return file.read()

def mul(stringput):
    return sum(int(a)*int(b) for (a,b) in re.findall(mul_pattern, stringput))

def part_one():
    return mul(get_input())

def part_two_bad():
    data = "do()" + get_input() + "don't()"
    summul = 0
    do_pattern = "do\(\).*?don't\(\)"
    for match in re.finditer(do_pattern, data):
        print match.group(0)
        print mul(match.group(0))
        summul += mul(match.group(0))
    return summul



def part_two():
    data = get_input() + "don't()"
    summul = 0
    do = True
    start = 0
    for i in xrange(len(data)):
        if do:
            if data[i:].startswith("don't()"):
                do = False
                print data[start:i]
                print mul(data[start:i])
                summul += mul(data[start:i])
        if not do:
            if data[i:].startswith("do()"):
                do = True
                start = i
    return summul
                 
print '\n\n\n\n\n\n\n\n\n\n'
print part_two()
print '\n\n\n\n\n\n\n'
print part_two_bad()
