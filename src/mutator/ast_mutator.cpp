#include "clang/AST/AST.h"
#include "clang/AST/RecursiveASTVisitor.h"
#include "clang/Frontend/FrontendActions.h"
#include "clang/Rewrite/Core/Rewriter.h"
#include "clang/Tooling/CommonOptionsParser.h"
#include "clang/Tooling/Tooling.h"
#include "llvm/Support/CommandLine.h"

#include <fstream>
#include <iostream>

using namespace clang;
using namespace clang::tooling;
using namespace llvm;

Rewriter TheRewriter;

class MyVisitor : public RecursiveASTVisitor<MyVisitor> {
public:
    explicit MyVisitor(ASTContext *Context) : Context(Context) {}

    bool VisitVarDecl(VarDecl *v) {
        if (v->getNameAsString() == "x") {
            SourceLocation loc = v->getLocation();

            TheRewriter.ReplaceText(loc, 1, "hacked_var");

            std::cout << "Renamed variable x -> hacked_var\n";
        }
        return true;
    }

private:
    ASTContext *Context;
};

class MyASTConsumer : public ASTConsumer {
public:
    explicit MyASTConsumer(ASTContext *Context)
        : Visitor(Context) {}

    void HandleTranslationUnit(ASTContext &Context) override {
        Visitor.TraverseDecl(Context.getTranslationUnitDecl());
    }

private:
    MyVisitor Visitor;
};

class MyFrontendAction : public ASTFrontendAction {
public:
    void EndSourceFileAction() override {
        SourceManager &SM = TheRewriter.getSourceMgr();

        std::error_code EC;
        llvm::raw_fd_ostream outFile(
            "outputs/ast_mutated.c",
            EC
        );

        TheRewriter.getEditBuffer(
            SM.getMainFileID()
        ).write(outFile);

        std::cout << "Mutated file written to outputs/ast_mutated.c\n";
    }

    std::unique_ptr<ASTConsumer> CreateASTConsumer(
        CompilerInstance &CI,
        StringRef file
    ) override {
        TheRewriter.setSourceMgr(
            CI.getSourceManager(),
            CI.getLangOpts()
        );

        return std::make_unique<MyASTConsumer>(
            &CI.getASTContext()
        );
    }
};

static cl::OptionCategory ToolCategory("ast-mutator");

int main(int argc, const char **argv) {
    auto ExpectedParser =
        CommonOptionsParser::create(argc, argv, ToolCategory);

    if (!ExpectedParser) {
        llvm::errs() << ExpectedParser.takeError();
        return 1;
    }

    CommonOptionsParser &OptionsParser =
        ExpectedParser.get();

    ClangTool Tool(
        OptionsParser.getCompilations(),
        OptionsParser.getSourcePathList()
    );

    return Tool.run(
        newFrontendActionFactory<MyFrontendAction>().get()
    );
}
