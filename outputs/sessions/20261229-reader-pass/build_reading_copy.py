import re,subprocess
t=open('/tmp/r.md',encoding='utf-8').read()
P=subprocess.run
def tex(s): return P(['pandoc','-f','markdown','-t','latex','--wrap=none'],input=s,capture_output=True,text=True,check=True).stdout.strip()
ep=re.search(r'> "(Towering.*?)"\n>\n> \*(.*?)\*\n',t,re.S); t=t.replace(ep.group(0),'')
out=[]
for c in re.split(r'^### Chapter ',t,flags=re.M)[1:]:
    num,rest=c.split('\n',1); m=re.match(r'\s*\*(.*?)\*\n',rest); dl=m.group(1); rest=rest[m.end():].strip()
    a,b=dl.rsplit(' · ',1)
    out.append(r'\chap{%s}{%s\\%s}'%(num.strip(),a.replace('Muerto · Paso','Muerto~·\\\\Paso').replace('Zacatecas · Chi','Zacatecas~·\\\\Chi').replace(' · ','~· '),b))
    first=True; ni=False
    for para in re.split(r'\n\s*\n',rest):
        para=para.strip()
        if not para: continue
        if para=='* * *': out.append(r'\brk'); ni=True; continue
        if para.startswith('>'): 
            out.append(r'\begin{letter}'+tex(re.sub(r'^> ?','',para,flags=re.M))+r'\end{letter}'); ni=True; continue
        x=tex(para)
        if first:
            w=x.split(' ',4); f=w[0]
            x=r'\lettrine{%s}{%s} %s'%(f[0],' '.join([f[1:]]+w[1:4]),w[4]); first=False
        elif ni: x=r'\noindent '+x
        ni=False; out.append(x)
q,at=ep.group(1),ep.group(2)
pre=r'''\documentclass[11pt,twoside]{article}
\usepackage[paperwidth=396bp,paperheight=612bp,left=59.05bp,textwidth=276.95bp,top=67.8bp,textheight=484bp,headheight=12bp,headsep=19.8bp,footskip=33.1bp]{geometry}
\usepackage{fontspec,microtype,lettrine,fancyhdr}
\usepackage[hidelinks,pdftitle={Pacifica}]{hyperref}
\defaultfontfeatures{Ligatures=TeX}
\setmainfont{EBGaramond_400Regular.ttf}[Path=./x/package/400Regular/,Numbers={OldStyle,Proportional},ItalicFont=EBGaramond_400Regular_Italic.ttf,ItalicFeatures={Path=./x/package/400Regular_Italic/,Numbers={OldStyle,Proportional}}]
\newfontfamily\sclet{EBGaramond_400Regular.ttf}[Path=./x/package/400Regular/,Letters=SmallCaps,LetterSpace=8,Numbers={OldStyle,Proportional}]
\newfontfamily\lin{EBGaramond_400Regular.ttf}[Path=./x/package/400Regular/,Numbers={Lining,Proportional}]
\newfontfamily\orn{orn.otf}[Path=./]
\usepackage[american]{babel}
\microtypesetup{protrusion=true}
\providecommand{\tightlist}{}
\AtBeginDocument{\fontsize{11.5pt}{15.2pt}\selectfont}
\evensidemargin=\oddsidemargin \topskip=11.5pt \parindent=15.3bp \parskip=0pt \raggedbottom
\widowpenalty=10000 \clubpenalty=10000 \emergencystretch=1.2em \tolerance=1200
\frenchspacing\finalhyphendemerits=100000000
\pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0pt}
\fancyhead[CE]{\fontsize{10}{12}\selectfont\sclet pacifica}
\fancyhead[CO]{\fontsize{10}{12}\selectfont\sclet the founding}
\fancyfoot[C]{\fontsize{10}{12}\selectfont\lin\thepage}
\fancypagestyle{open}{\fancyhead{}}
\setcounter{DefaultLines}{3}\renewcommand{\LettrineFontHook}{\lin}
\renewcommand{\LettrineTextFont}{\sclet}\setlength{\DefaultFindent}{1.2pt}\setlength{\DefaultNindent}{0pt}
\newcommand{\chap}[2]{\clearpage\thispagestyle{open}\phantomsection\pdfbookmark[0]{#1}{c#1}%
 \vbox to 87.9bp{\vfil\centering\fontsize{22}{22}\selectfont\lin #1\par\vskip0pt}\nointerlineskip
 \vskip 18.5bp{\centering\itshape\strut #2\strut\par}\vskip 34bp\noindent\ignorespaces}
\newcommand{\brk}{\par\nopagebreak[1]\vskip 11bp{\centering *\hspace{1.3em}*\hspace{1.3em}*\par}\nobreak\vskip 11bp\relax}
\newenvironment{letter}{\par\vskip 8bp\leftskip=20.6bp\rightskip=20.6bp\noindent\fontsize{10.8}{14.4}\selectfont\ignorespaces}{\par\vskip 8bp}
\begin{document}
\begin{titlepage}\centering\thispagestyle{empty}
\vspace*{148.1bp}{\fontsize{34}{34}\selectfont\addfontfeatures{LetterSpace=8}PACIFICA\par}
\vskip 22.5bp{\fontsize{12}{14}\selectfont\itshape Book One: The Founding\par}
\vskip 56bp{\orn\fontsize{14.4}{16}\selectfont ❦\par}
\vfill\vskip0pt{\fontsize{10}{12}\selectfont\sclet reading copy · december 2026\par}\vskip-3.2bp
\end{titlepage}
\thispagestyle{empty}\vspace*{150bp}
{\leftskip=25.3bp\rightskip=25.3bp\fontsize{10.5}{14}\selectfont\noindent ``QQ''\par\vskip 6bp\noindent\itshape AA\par}
\clearpage\setcounter{page}{1}
'''.replace('QQ',q.replace('...','… ').replace('…  ','… ')).replace('AA',tex(at).replace("Springfield, ","Springfield,\\\\ "))
open('b.tex','w',encoding='utf-8').write(pre+'\n\n'.join(out)+'\n\\end{document}\n')
