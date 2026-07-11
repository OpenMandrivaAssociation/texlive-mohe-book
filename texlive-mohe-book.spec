%global tl_name mohe-book
%global tl_revision 74912

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0.0
Release:	%{tl_revision}.1
Summary:	Typeset authored, translated, and research books according to mohe rules
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/xetex/latex/mohe-book
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/mohe-book.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/mohe-book.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The mohe-book LaTeX class is a specialized template designed to
streamline the typesetting of academic and educational materials,
including authored textbooks, translated works, research publications,
and course materials. Tailored for faculty members and academic staff in
Afghanistan, it adheres to rigorous scholarly standards while offering
customizable layouts for bilingual (e.g., Dari-English) or multilingual
content. Key features include preconfigured chapter/section styles,
support for complex scripts, and templates for front matter (prefaces,
dedications) and back matter (bibliographies, indices). The package aims
to simplify the creation of professional-grade academic documents,
ensuring consistency and compliance with institutional or regional
publishing guidelines.

