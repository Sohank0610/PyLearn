import * as React from "react"
import { cva, type VariantProps } from "class-variance-authority"
import { cn } from "cn"
import { Slot } from "radix-ui"

const buttonVariants = cva(
  "group/button inline-flex shrink-0 cursor-pointer items-center justify-center gap-2 rounded-lg ink font-bold whitespace-nowrap text-foreground outline-none select-none transition-[transform,box-shadow] duration-150 ease-out hover:translate-x-0.5 hover:translate-y-0.5 hover:shadow-hard-sm active:translate-x-1 active:translate-y-1 active:shadow-none focus-visible:outline-3 focus-visible:outline-offset-2 focus-visible:outline-ring disabled:pointer-events-none disabled:opacity-50 aria-invalid:border-destructive [&_svg]:pointer-events-none [&_svg]:shrink-0 [&_svg:not([class*='size-'])]:size-4",
  {
    variants: {
      variant: {
        default: "bg-primary text-on-accent shadow-hard",
        secondary: "bg-surface text-foreground shadow-hard",
        outline: "bg-surface text-foreground shadow-hard",
        teal: "bg-teal text-on-accent shadow-hard",
        highlight: "bg-highlight text-on-accent shadow-hard",
        veda: "bg-veda text-veda-foreground shadow-hard",
        ink: "bg-foreground text-background shadow-[5px_5px_0_var(--veda)] hover:shadow-[3px_3px_0_var(--veda)]",
        destructive: "bg-danger text-on-accent shadow-hard",
        ghost:
          "border-transparent shadow-none hover:translate-x-0 hover:translate-y-0 hover:border-outline hover:bg-surface hover:shadow-none active:translate-x-0 active:translate-y-0",
        link: "border-transparent px-0 text-foreground underline decoration-2 underline-offset-4 shadow-none hover:translate-x-0 hover:translate-y-0 hover:shadow-none hover:decoration-primary",
      },
      size: {
        default: "h-12 px-5 text-base",
        sm: "h-11 rounded-md px-4 text-sm",
        xs: "h-9 rounded-md px-3 text-xs",
        lg: "h-14 px-7 text-lg shadow-hard-lg",
        icon: "size-11",
        "icon-xs": "size-9 rounded-md",
        "icon-sm": "size-10 rounded-md",
        "icon-lg": "size-12",
      },
    },
    defaultVariants: {
      variant: "default",
      size: "default",
    },
  }
)

function Button({
  className,
  variant = "default",
  size = "default",
  asChild = false,
  ...props
}: React.ComponentProps<"button"> &
  VariantProps<typeof buttonVariants> & {
    asChild?: boolean
  }) {
  const Comp = asChild ? Slot.Root : "button"

  return (
    <Comp
      data-slot="button"
      data-variant={variant}
      data-size={size}
      className={cn(buttonVariants({ variant, size, className }))}
      {...props}
    />
  )
}

export { Button, buttonVariants }
